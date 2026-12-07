
from odoo import http
from odoo.http import request


class FleetApi(http.Controller):

    @http.route('/api/vehicles', type='json', auth='user')
    def get_vehicles(self):
        vehicles = request.env['my.fleet.vehicle'].search([
            ('is_available', '=', True)
        ])

        data = []
        for vehicle in vehicles:
            data.append({
                'id': vehicle.id,
                'name': vehicle.name,
                'plate_number': vehicle.plate_number,
                'model': vehicle.model,
                'year': vehicle.year,
            })

        return data
