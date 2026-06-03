from odoo import models, fields, api


class CattleFeedLog(models.Model):
    _name = 'cattle.feed.log'
    _description = ' السلاج'

    from_date = fields.Date(
        string=" من تاريخ "
    )
    to_date = fields.Date(
        string=" الى تاريخ "
    )
    number_of_days=fields.Integer(string='عدد الايام',compute='_compute_number_of_days',store=True)
    qty = fields.Float(
        string="الكميةاليومية (كجم)",

    )
    total_quantity = fields.Float(string='اجمالى الكمية',compute='_compute_total_quantity',store=True)
    unit_price = fields.Float(
        string="سعر الكيلو"
    )

    total_feed_cost = fields.Float(
        string="إجمالي التكلفة",
        compute="_compute_total_cost",
        store=True
    )
    batch_id = fields.Many2one(
        'cattle.batch',
        string="الدفعة",
        store=True
    )

    @api.depends('from_date', 'to_date')
    def _compute_number_of_days(self):
        for rec in self:
            if rec.from_date and rec.to_date:
                rec.number_of_days = (rec.to_date - rec.from_date).days + 1
            else:
                rec.number_of_days = 0


    @api.depends('qty', 'number_of_days')
    def _compute_total_quantity(self):
        for rec in self:
            rec.total_quantity = rec.qty * rec.number_of_days

    @api.depends('total_quantity', 'unit_price')
    def _compute_total_cost(self):
        for record in self:
            record.total_feed_cost = record.total_quantity * record.unit_price

