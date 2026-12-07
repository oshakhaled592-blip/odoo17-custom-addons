from odoo import models, fields, api
from odoo.exceptions import ValidationError



class TodoTask(models.Model):
    _name = 'todo.task'
    _description = 'Todo Task'

    name = fields.Char(string='Name', required=True)
    description = fields.Text()
    deadline = fields.Date(string='Deadline')
    is_done = fields.Boolean(string='Is Done', default=False)
    project_id = fields.Many2one('todo.project')
    tag_ids = fields.Many2many('todo.tag', string='Tags')
    assignee_id = fields.Many2one('res.users')


    @api.onchange('project_id')
    def onchange_project_id(self):
        if self.project_id:
            self.deadline = self.project_id.deadline


    @api.constrains('deadline', 'project_id')
    def _check_deadline(self):
        for task in self:
            if task.project_id.deadline and task.deadline > task.project_id.deadline:
                raise ValidationError( 'Task deadline cannot be greater than project deadline!')

    def action_mark_as_done(self):
        for rec in self:
            rec.write({'is_done': True})

    def action_open_deadline_wizard(self):
        return self.env.ref('todo_app.action_todo_deadline_wizard').read()[0]
