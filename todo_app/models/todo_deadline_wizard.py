from odoo import models, fields

class TodoDeadlineWizard(models.TransientModel):
    _name = 'todo.deadline.wizard'
    _description = 'Todo Deadline Wizard'


    new_deadline = fields.Date(string='New Deadline', required=True)

    reason = fields.Char(string='Reason')

    def action_update_deadline_wizard(self):
        active_ids = self.env.context.get('active_ids')
        tasks = self.env['todo.task'].browse(active_ids)

        for rec in tasks:
            rec.write({
                'deadline': self.new_deadline,
                'description': self.reason,
            })

