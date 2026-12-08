from odoo import api, models, _
from odoo.exceptions import AccessError


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    def _atk_check_adjustment_access(self):
        if not self.env.su and not self.env.user.has_group('stock.group_stock_manager'):
            raise AccessError(_(
                'Penyesuaian stok hanya boleh dilakukan administrator Inventory.'
            ))

    @api.model_create_multi
    def create(self, vals_list):
        if any({'inventory_quantity', 'inventory_quantity_auto_apply'} & vals.keys()
               for vals in vals_list):
            self._atk_check_adjustment_access()
        return super().create(vals_list)

    def write(self, vals):
        if {'inventory_quantity', 'inventory_quantity_auto_apply'} & vals.keys():
            self._atk_check_adjustment_access()
        return super().write(vals)

    def action_apply_inventory(self, date=None):
        self._atk_check_adjustment_access()
        return super().action_apply_inventory(date=date)

    def _apply_inventory(self, date=None):
        self._atk_check_adjustment_access()
        return super()._apply_inventory(date=date)
