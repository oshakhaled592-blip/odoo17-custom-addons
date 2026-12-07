{

    'name': 'To Do App',
    'author': 'Shahd Khaled',
    'category': 'Productivity',
    'version': '17.0.1.0.0',
    'depends': ['base', 'sale', 'account', 'mail', 'contacts'],

'data': [
    'security/security.xml',
    'security/ir.model.access.csv',
    'reports/project_report.xml',
    'views/base_menu.xml',
    'views/todo_task_view.xml',
    'views/todo_deadline_wizard_view.xml',
    'views/todo_project_view.xml',
    'views/res_partner_view.xml',
],


    'assets':{
        'web.assets_backend': ['app_one/static/src/css/property.css']
    },
    'application': True,

}
