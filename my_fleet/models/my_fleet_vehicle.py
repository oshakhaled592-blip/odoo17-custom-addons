from odoo import models, fields, api

class MyFleetVehicle(models.Model):
    _name = 'my.fleet.vehicle'
    _description = 'My Fleet Vehicle'

    name = fields.Char(string='Vehicle Name')
    plate_number = fields.Char(string='Plate Number')
    model = fields.Char(string='Model')
    year = fields.Integer(string='Year')

    _sql_constraints = [('plate_number_unique', 'unique(plate_number)', 'Plate number must be unique! ')]