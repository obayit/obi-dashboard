from odoo import http
from odoo.http import request


class ObiDashboard(http.Controller):
    @http.route('/obi_dashboard/data', auth='user', type='json')
    def get_dashboard_data(self, *args, **kw):
        view_id = kw['view_id']
        view_obj = request.env['obi.dashboard.view'].browse(view_id)
        return view_obj._get_api_data()
