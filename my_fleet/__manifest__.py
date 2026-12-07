{
    'name': 'My Fleet',
    'author': 'Shahd Khaled',
    'category': 'Productivity',
    'version': '17.0.1.0.0',
    'depends': ['base'],

    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/my_fleet_driver_view.xml',
        'views/my_fleet_vehicle_view.xml',
        'views/my_fleet_trip_view.xml',
        'reports/fleet_report.xml',
        'views/base_menu.xml',
    ],

    'application': True,
}
