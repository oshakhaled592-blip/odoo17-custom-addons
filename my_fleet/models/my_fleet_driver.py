from odoo import models, fields, api

class MyFleetDriver(models.Model):
    _name = 'my.fleet.driver'
    _description = 'My Fleet Driver'

    name = fields.Char(string='Driver Name')
    phone_number = fields.Char(string='Phone Number')
    driving_license = fields.Char(string='Driving License')