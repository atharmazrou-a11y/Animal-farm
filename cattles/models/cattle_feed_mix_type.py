from odoo import api, fields, models


class CattleFeedMixType(models.Model):
    _name = 'cattle.feed.mix.type'
    _description = 'جدول نوع الخلطة'
    _order = 'id asc'

    # 1. الحقول الأساسية
    feed_name = fields.Char(string="مادة العلف", required=True)
    qty = fields.Float(string="كمية المادة (كجم)", default=0.0)
    protein_percent = fields.Float(string="نسبة البروتين في المادة %", default=0.0)
    price_unit = fields.Float(string="السعر / الكيلو", default=0.0)

    # 2. الحقول المحسوبة (تم إزالة store=True لتجربة الحل الأسرع، أو اتبع الملاحظة بالأسفل)
    protein_qty = fields.Float(string="كمية البروتين من المادة كجم", compute="_compute_line_values", store=True,readonly=False)
    cost = fields.Float(string="التكلفة", compute="_compute_line_values", store=True,readonly=False)

    # العلاقات
    batch_id = fields.Many2one('cattle.batch', string="الدفعة المستهدفة")
    cattle_mix_id = fields.Many2one('cattle.mix')

    @api.depends('qty', 'protein_percent', 'price_unit')
    def _compute_line_values(self):
        for line in self:
            # استخدام قيم افتراضية آمنة للحساب وتجنب الأخطاء
            qty = line.qty or 0.0
            protein_percent = line.protein_percent or 0.0
            price_unit = line.price_unit or 0.0

            # الحساب الفعلي
            line.protein_qty = (qty * protein_percent) / 100.0
            line.cost = qty * price_unit