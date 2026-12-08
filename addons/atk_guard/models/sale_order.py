from odoo import models, _
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_confirm(self):
        for order in self:
            lines = order.order_line.filtered(lambda line: not line.display_type)
            if not lines:
                raise ValidationError(_(
                    'Pesanan harus memiliki minimal satu barang sebelum dikonfirmasi.'
                ))
            if any(line.product_uom_qty <= 0 for line in lines):
                raise ValidationError(_(
                    'Jumlah setiap barang harus lebih dari nol sebelum pesanan dikonfirmasi.'
                ))
        return super().action_confirm()
