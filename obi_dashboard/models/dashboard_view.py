import time

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from odoo.tools.safe_eval import safe_eval


class obi_dashboard_view(models.Model):
    _name = "obi.dashboard.view"
    _description = "Obi Dashboard View"
    _order = "sequence, id desc"

    screen_id = fields.Many2one('obi.dashboard.screen')
    sequence = fields.Integer('Sequence')
    name = fields.Char(required=True)
    type = fields.Selection([
        ('line_graph', 'Line Graph'),
        ('pie_chart', 'Pie Chart'),
        ('bar_chart', 'Bar Chart'),
        ('number', 'Number'),
    ], default='line_graph')
    model_id = fields.Many2one('ir.model', ondelete='set null')
    domain = fields.Text()
    number_type = fields.Selection([
        ('count', 'Count'),
        ('field_sum', 'Field Sum'),
    ])
    sum_field_id = fields.Many2one('ir.model.fields', ondelete='set null')
    x_field_ids = fields.One2many('obi.dashboard.field', 'x_view_id', string=' X axis Fields', copy=True)  # add: validation, at least one field required
    y_field_ids = fields.One2many('obi.dashboard.field', 'y_view_id', string=' Y axis Fields', copy=True)  # add: validation, at least one field required
    metric_ids = fields.One2many('obi.dashboard.view.metric', 'view_id')
    enable_metrics = fields.Boolean()
    metrics_average_duration = fields.Float(compute='_compute_metrics_average_duration', string='Average Duration (Seconds)')
    polling_interval_milliseconds = fields.Integer('Polling Interval (Milliseconds)')
    # enabled = fields.Boolean(default=True), add enabled field ?

    def _compute_metrics_average_duration(self):
        for r in self:
            r.metrics_average_duration = 0
            if r.enable_metrics:
                data = self.env['obi.dashboard.view.metric'].search(domain=[('view_id', '=', r.id)]).read(['duration_seconds'])
                total = 0
                for value in data:
                    total += value['duration_seconds']
                if len(data):
                    # don't divide by zero
                    r.metrics_average_duration = total / len(data)

    def _get_view_domain(self):
        # todo: implement
        return safe_eval(self.domain)

    def _get_api_data(self, x_field_id=None, y_field_id=None, sum_field_id=None):
        if self.type in ['line_graph', 'pie_chart', 'bar_chart']:
            return self._get_api_data_chart(x_field_id=x_field_id, y_field_id=y_field_id)
        elif self.type == 'number':
            return self._get_api_data_number(sum_field_id=sum_field_id)

    def _get_api_data_number(self, sum_field_id=None):
        metrics_start_time = time.time()
        domain = self._get_view_domain()
        sum_field_id = sum_field_id or self.sum_field_id
        if self.number_type == 'field_sum':
            number_value = sum([dat[sum_field_id.name] for dat in self.env[self.model_id.model].search(domain).read([sum_field_id.name])])
        else:
            number_value = self.env[self.model_id.model].search_count(domain)

        response = {
            'value': "{:0,.2f}".format(number_value) if isinstance(number_value, float) else f'{number_value}',
        }
        if self.enable_metrics:
            self.env['obi.dashboard.view.metric'].create({
                'duration_seconds': time.time() - metrics_start_time,
                'view_id': self.id,
            })
        return response

    def _get_api_data_chart(self, x_field_id=None, y_field_id=None):
        metrics_start_time = time.time()
        domain = self._get_view_domain()
        if not x_field_id:
            x_field_id = self.x_field_ids[0]
        if not y_field_id:
            y_field_id = self.y_field_ids[0]

        groupby = x_field_id.field_id.name
        if x_field_id.date_group_by:
            groupby = f'{x_field_id.field_id.name}:{x_field_id.date_group_by}'
        labels = []
        values = []
        group_data = self.env[self.model_id.model].read_group(domain=domain, fields=[x_field_id.name, y_field_id.name], groupby=[groupby])
        for item in group_data:
            labels.append(item[groupby])
            values.append(item[y_field_id.name])
        response = {
            'labels': labels,
            'values': values,
        }
        if self.enable_metrics:
            self.env['obi.dashboard.view.metric'].create({
                'duration_seconds': time.time() - metrics_start_time,
                'view_id': self.id,
            })
        return response


class obi_dashboard_view_metric(models.Model):
    _name = "obi.dashboard.view.metric"
    _description = "Obi Dashboard View Metric"
    _order = "id desc"

    view_id = fields.Many2one('obi.dashboard.view')
    duration_seconds = fields.Integer('Duration in Seconds')
