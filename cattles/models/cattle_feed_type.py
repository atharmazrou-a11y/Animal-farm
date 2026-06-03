from odoo import models, fields,api

class CattleFeedType(models.Model):
    _name = 'cattle.feed.type'
    _description = ' العلف'
    _rec_name = 'cattle_mix_id'

    from_date=fields.Date(string='من تاريخ')
    to_date=fields.Date(string='الى تاريخ')
    cattle_mix_id = fields.Many2one('cattle.mix',string="اسم الخلطة")
    quantity=fields.Float(string="الكمية اليومية")
    number_of_days=fields.Integer(string="عدد الايام",compute='_compute_number_of_days',store=True)
    total_quantity=fields.Float(string="اجمالى الكمية",compute='_compute_total_quantity',store=True)
    price_of_kilo=fields.Float(string="سعر الكيلو",related="cattle_mix_id.price_for_kilo")
    cost=fields.Float(string="التكلفة",compute='_compute_cost',store=True)
    batch_id = fields.Many2one('cattle.batch', string="الدفعة / الدورة", required=True)    # الحسابات المالية (مبسطة)

    @api.depends('from_date', 'to_date')
    def _compute_number_of_days(self):
        for rec in self:
            if rec.from_date and rec.to_date:
                rec.number_of_days = (rec.to_date - rec.from_date).days +1
            else:
                rec.number_of_days = 0

    @api.depends('quantity','number_of_days')
    def _compute_total_quantity(self):
        for rec in self:
            rec.total_quantity = rec.quantity * rec.number_of_days

    @api.depends('total_quantity','price_of_kilo')
    def _compute_cost(self):
        for rec in self:
            rec.cost = rec.price_of_kilo * rec.total_quantity
