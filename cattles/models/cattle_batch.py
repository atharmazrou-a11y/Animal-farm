from odoo import api, fields, models


class CattleBatch(models.Model):
    _name = 'cattle.batch'
    _description = 'دورة تسمين'
    _order = 'id asc'


    name = fields.Char(string="اسم الدفعة", required=True, placeholder="مثلاً: دفعة ربيع 2026")
    start_date = fields.Date(string="تاريخ البدء", default=fields.Date.context_today)
    end_date = fields.Date(string="تاريخ الانتهاء المتوقع")
    cattle_feed_type_ids=fields.One2many('cattle.feed.type','batch_id',string='العلف')
    cattle_feed_log_ids=fields.One2many('cattle.feed.log','batch_id',string='السلاج')
    total_cattle_count = fields.Integer(string="عدد الرؤوس", store=True)
    batch_purchase_cost = fields.Float(string="تكلفة شراء الدفعة")
    added_cost = fields.Float(string="التكاليف غير المباشرة")
    avg_cattle_weight = fields.Float(string="متوسط وزن العجل")
    avg_cattle_price = fields.Float(string="متوسط سعر العجل", compute="_compute_avg_price", store=True)
    avg_kg_price = fields.Float(string="سعر الكيلو (شراء)", compute="_compute_avg_kg_price", store=True)
    total_medical_cost = fields.Float(string="إجمالي المصاريف الطبية التحصينية")
    cattle_feed_log_id = fields.Many2one('cattle.feed.log')
    sum_cost_feed = fields.Float(string='إجمالي تكلفة العلف',compute='_compute_sum_cost_feed',store=True)
    sum_cost_eslag = fields.Float(string='إجمالي تكلفة السلاج',compute='_compute_sum_cost_eslag',store=True)

    @api.depends('batch_purchase_cost', 'added_cost', 'total_cattle_count')
    def _compute_avg_price(self):
        for reg in self:
            total_cost = reg.batch_purchase_cost + reg.added_cost
            reg.avg_cattle_price = total_cost / reg.total_cattle_count if reg.total_cattle_count > 0 else 0

    # التعديل هنا: الحساب يعتمد على متوسط السعر والوزن
    @api.depends('avg_cattle_price', 'avg_cattle_weight')
    def _compute_avg_kg_price(self):
        for reg in self:
            reg.avg_kg_price = reg.avg_cattle_price / reg.avg_cattle_weight if reg.avg_cattle_weight > 0 else 0

    @api.depends('cattle_feed_type_ids.cost')
    def _compute_sum_cost_feed(self):
        for rec in self:
            # استخدام mapped هو الطريقة الأفضل في أودو لتجميع القيم وتجنب الأخطاء
            rec.sum_cost_feed = sum(rec.cattle_feed_type_ids.mapped('cost'))

    @api.depends('cattle_feed_log_ids.total_feed_cost')
    def _compute_sum_cost_eslag(self):
        for rec in self:
            # استخدام mapped هو الطريقة الأفضل في أودو لتجميع القيم وتجنب الأخطاء
            rec.sum_cost_eslag = sum(rec.cattle_feed_log_ids.mapped('total_feed_cost'))