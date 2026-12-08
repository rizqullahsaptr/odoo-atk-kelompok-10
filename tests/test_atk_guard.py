import json
from odoo.exceptions import AccessError, ValidationError, UserError
results = []
class RollbackTest(Exception):
    pass

def run(name, function):
    try:
        with env.cr.savepoint():
            function()
            raise RollbackTest()
    except RollbackTest:
        results.append({'case': name, 'pass': True})
    except Exception as exc:
        results.append({'case': name, 'pass': False, 'error': type(exc).__name__ + ': ' + str(exc)})

def denied(function):
    try:
        function()
    except AccessError:
        return
    raise AssertionError('Operation unexpectedly permitted')

warehouse = env['res.users'].search([('login','=','gudang_atk')], limit=1)
sales = env['res.users'].search([('login','=','penjualan_atk')], limit=1)
admin = env.ref('base.user_admin')
assert warehouse and sales and admin.has_group('stock.group_stock_manager')
product = env['product.product'].search([('default_code','=','ATK-002')], limit=1)
quant = env['stock.quant'].search([('product_id','=',product.id), ('location_id.usage','=','internal'), ('quantity','>',0)], limit=1)
assert quant
wq = quant.with_user(warehouse).with_context(inventory_mode=True)
run('warehouse_count_write_denied', lambda: denied(lambda: wq.write({'inventory_quantity': quant.quantity})))
run('warehouse_auto_apply_write_denied', lambda: denied(lambda: wq.write({'inventory_quantity_auto_apply': quant.quantity})))
run('warehouse_apply_denied', lambda: denied(lambda: wq.action_apply_inventory()))
run('warehouse_count_create_denied', lambda: denied(lambda: env['stock.quant'].with_user(warehouse).with_context(inventory_mode=True).create({'product_id': product.id, 'location_id': quant.location_id.id, 'inventory_quantity': quant.quantity})))
run('warehouse_product_price_write_denied', lambda: denied(lambda: product.with_user(warehouse).write({'list_price': product.list_price})))
run('sales_apply_denied', lambda: denied(lambda: quant.with_user(sales).action_apply_inventory()))

def admin_adjustment():
    q = quant.with_user(admin).with_context(inventory_mode=True)
    before = q.quantity
    q.write({'inventory_quantity': before})
    q.action_apply_inventory()
    assert q.quantity == before
run('inventory_admin_adjustment_allowed', admin_adjustment)

partner = env['res.partner'].search([('name','=','Pelanggan Simulasi 3')], limit=1)

def sales_validation(qty):
    vals = {'partner_id':partner.id, 'user_id':sales.id}
    if qty is not None:
        vals['order_line'] = [(0,0,{'product_id':product.id,'product_uom_qty':qty,'price_unit':3000})]
    order = env['sale.order'].with_user(sales).create(vals)
    try:
        order.action_confirm()
    except ValidationError:
        assert qty is None or qty <= 0
        assert order.state == 'draft'
        return
    assert qty is not None and qty > 0 and order.state == 'sale'
for name, qty in [('empty',None),('zero',0),('negative',-1)]:
    run('sales_'+name+'_denied', lambda qty=qty: sales_validation(qty))

def normal_delivery():
    before = quant.quantity
    order = env['sale.order'].with_user(sales).create({'partner_id':partner.id, 'user_id':sales.id, 'order_line':[(0,0,{'product_id':product.id,'product_uom_qty':1,'price_unit':3000})]})
    order.action_confirm()
    assert order.state == 'sale'
    picking = order.sudo().picking_ids.with_user(warehouse)
    assert len(picking) == 1
    picking.action_assign()
    picking.move_ids.write({'quantity':1, 'picked':True})
    picking.with_context(skip_backorder=True).button_validate()
    assert picking.state == 'done'
    assert quant.quantity == before - 1
run('sales_confirm_and_warehouse_delivery_allowed', normal_delivery)
def sales_delivery_denied():
    before = quant.quantity
    order = env['sale.order'].with_user(sales).create({'partner_id':partner.id, 'user_id':sales.id, 'order_line':[(0,0,{'product_id':product.id,'product_uom_qty':1,'price_unit':3000})]})
    order.action_confirm()
    picking = order.sudo().picking_ids
    state_before = picking.state
    denied(lambda: picking.with_user(sales).button_validate())
    assert picking.state == state_before
    assert quant.quantity == before
run('sales_delivery_validation_denied', sales_delivery_denied)

def new_delivery(qty=2):
    order = env['sale.order'].with_user(sales).create({'partner_id':partner.id, 'user_id':sales.id, 'order_line':[(0,0,{'product_id':product.id,'product_uom_qty':qty,'price_unit':3000})]})
    order.action_confirm()
    picking = order.sudo().picking_ids.with_user(warehouse)
    assert len(picking) == 1
    picking.action_assign()
    return order,picking

def mismatch_denied(actual):
    before = quant.quantity
    order,picking = new_delivery(2)
    picking.move_ids.write({'quantity':actual, 'picked':True})
    state_before = picking.state
    try:
        picking.button_validate()
    except ValidationError as exc:
        assert 'Demand' in str(exc)
    else:
        raise AssertionError('Mismatched quantity was not rejected')
    assert picking.state == state_before and picking.state != 'done'
    assert quant.quantity == before
run('delivery_under_quantity_denied', lambda: mismatch_denied(1))
run('delivery_over_quantity_denied', lambda: mismatch_denied(3))

def completed_delivery():
    order,picking = new_delivery(1)
    picking.move_ids.write({'quantity':1,'picked':True})
    picking.with_context(skip_backorder=True).button_validate()
    assert picking.state == 'done'
    return order,picking

def repeat_validation():
    order,picking = completed_delivery()
    after_first = quant.quantity
    try:
        picking.button_validate()
    except UserError:
        pass
    assert picking.state == 'done' and quant.quantity == after_first
run('completed_delivery_repeat_no_double_deduction', repeat_validation)

def cancel_completed_denied():
    order,picking = completed_delivery()
    before = quant.quantity
    try:
        picking.action_cancel()
    except UserError:
        pass
    assert picking.exists() and picking.state == 'done'
    assert quant.quantity == before
run('completed_delivery_cancellation_denied', cancel_completed_denied)

def cancel_before_done():
    before = quant.quantity
    reserved_before = sum(env['stock.quant'].search([('product_id','=',product.id),('location_id.usage','=','internal')]).mapped('reserved_quantity'))
    order,picking = new_delivery(1)
    order.with_context(disable_cancel_warning=True).action_cancel()
    assert order.state == 'cancel' and picking.sudo().state == 'cancel'
    assert quant.quantity == before
    reserved_after = sum(env['stock.quant'].search([('product_id','=',product.id),('location_id.usage','=','internal')]).mapped('reserved_quantity'))
    assert reserved_after == reserved_before
run('cancel_order_releases_reservation_without_stock_change', cancel_before_done)

env.cr.rollback()
print('ATK_SECURITY_TEST_RESULTS=' + json.dumps(results))
assert all(item['pass'] for item in results), 'One or more tests failed'
