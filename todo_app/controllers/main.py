from odoo import http
from odoo.http import request


class TodoController(http.Controller):

    @http.route('/api/tasks', type='json', auth='user')
    def get_tasks(self):
        tasks = request.env['todo.task'].search([])

        tasks_list = []
        for task in tasks:
            tasks_list.append({
                'id': task.id,
                'name': task.name,
                'is_done': task.is_done,
            })

        return tasks_list

    @http.route('/api/tasks/create', type='json', auth='user',methods = ['POST'])
    def create_task(self, **kwargs):
        task = request.env['todo.task'].create({
            'name': kwargs.get('name')
        })
        return {
            'id': task.id
        }
