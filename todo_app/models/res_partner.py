
from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_project_manager = fields.Boolean(
        string='Is Project Manager'
    )

    project_count = fields.Integer(
        string='To Do Projects',
        compute='_compute_project_count'
    )

    def _compute_project_count(self):
        for partner in self:
            partner.project_count = self.env['todo.project'].search_count([
                ('manager_id', '=', partner.id)
            ])
