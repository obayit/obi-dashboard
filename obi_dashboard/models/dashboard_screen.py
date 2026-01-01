from odoo import api, fields, models, _


class obi_dashboard_screen(models.Model):
    _name = "obi.dashboard.screen"
    _description = "OBI Dashboard Screen"
    _order = "sequence, id desc"

    sequence = fields.Integer('Sequence')
    name = fields.Char(required=True)
    view_ids = fields.One2many('obi.dashboard.view', 'screen_id', copy=True)
    # ordered_view_ids = fields.One2many('obi.dashboard.view', compute='_compute_ordered_view_ids')

    # def _compute_ordered_view_ids(self):
    #     for r in self:
    #         res = self.env['obi.dashboard.view'].search([('id', 'in', self.view_ids.ids)])
    #         print('#res')
    #         print(res)
    #         r.ordered_view_ids = res
