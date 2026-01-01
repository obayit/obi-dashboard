from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class obi_dashboard_field(models.Model):
    _name = 'obi.dashboard.field'

    sequence = fields.Integer('Sequence')
    x_view_id = fields.Many2one('obi.dashboard.view')
    y_view_id = fields.Many2one('obi.dashboard.view')
    model_id = fields.Many2one('ir.model', compute='_compute_model')
    field_id = fields.Many2one('ir.model.fields', ondelete='set null')
    name = fields.Char(related='field_id.name', readonly=True)
    description = fields.Char()
    date_group_by = fields.Selection([
        ('day', 'Daily'),
        ('month', 'Monthly'),
        ('yearly', 'Yearly'),
    ])
    field_ttype = fields.Selection(related='field_id.ttype')

    @api.depends('x_view_id', 'y_view_id')
    def _compute_model(self):
        for r in self:
            if r.x_view_id:
                r.model_id = r.x_view_id.model_id
            elif r.y_view_id:
                r.model_id = r.y_view_id.model_id
            else:
                r.model_id = False
