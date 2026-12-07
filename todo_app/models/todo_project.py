from odoo import models, fields, api


class TodoProject(models.Model):
    _name = 'todo.project'
    _description = 'Todo Project'

    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description')
    task_ids = fields.One2many('todo.task', 'project_id')
    progress = fields.Float(string='Progress', compute='_compute_progress')
    deadline = fields.Date(string='Deadline')
    manager_id = fields.Many2one('res.partner', domain="[('is_project_manager', '=', True)]")


    @api.depends('task_ids.is_done')
    def _compute_progress(self):
        for task in self:
            total_tasks = len(task.task_ids)
            completed_tasks = len(task.task_ids.filtered('is_done'))
            if total_tasks:
                task.progress= (completed_tasks / total_tasks * 100)

            else:
                task.progress = 0