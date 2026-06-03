from odoo import fields, models,api

class Cattle_mix(models.Model):
    _name='cattle.mix'
    _order='id asc'



    name=fields.Char(string="اسم الخلطة")
    date_mix=fields.Date(string ="تاريخ الخلطة")

    cattle_feed_mix_type_ids=fields.One2many('cattle.feed.mix.type','cattle_mix_id',string='مكونات الخلطة')

    price_for_kilo=fields.Float(compute='_get_price_for_kilo',string='السعر*الكيلو',store=True)

    percent_for_prot=fields.Float(compute='_get_percent_for_prot',string='نسبة البروتين',digits=(16,4),store=True)

    @api.depends('cattle_feed_mix_type_ids.cost', 'cattle_feed_mix_type_ids.qty')
    def _get_price_for_kilo(self):
        for rec in self:
            total_cost = sum(rec.cattle_feed_mix_type_ids.mapped('cost'))
            total_qty = sum(rec.cattle_feed_mix_type_ids.mapped('qty'))

            rec.price_for_kilo = total_cost / total_qty if total_qty else 0.0

    @api.depends('cattle_feed_mix_type_ids.protein_qty', 'cattle_feed_mix_type_ids.qty')
    def _get_percent_for_prot(self):
        for rec in self:
            total_protein = sum(rec.cattle_feed_mix_type_ids.mapped('protein_qty'))
            total_qty = sum(rec.cattle_feed_mix_type_ids.mapped('qty'))

            rec.percent_for_prot = total_protein  / total_qty if total_qty else 0.0
