from odoo import models, _
from odoo.exceptions import AccessError, ValidationError


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def button_validate(self):
        if not self.env.su and not self.env.user.has_group('stock.group_stock_user'):
            raise AccessError(_(
                'Validasi pengiriman hanya boleh dilakukan pengguna Inventory.'
            ))
        # The ATK blueprint uses full, one-step sales deliveries. Receipts and
        # returns retain their standard workflow. Completed records are skipped
        # so a repeated action remains governed by the standard idempotency checks.
        for picking in self:
            if (picking.state in ('done', 'cancel')
                    or picking.picking_type_id.code != 'outgoing'
                    or not picking.sale_id):
                continue
            moves = picking.move_ids.filtered(lambda move: move.state != 'cancel')
            if not moves:
                raise ValidationError(_('Pengiriman harus memiliki barang.'))
            for move in moves:
                if (move.product_uom.compare(move.product_uom_qty, 0) <= 0
                        or move.product_uom.compare(move.quantity, move.product_uom_qty) != 0):
                    raise ValidationError(_(
                        'Jumlah pengiriman harus sama dengan Demand pesanan. '
                        'Jumlah kurang atau berlebih tidak boleh divalidasi.'
                    ))
        return super().button_validate()
