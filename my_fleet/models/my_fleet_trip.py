from odoo import models, fields, api
from odoo.exceptions import ValidationError

class MyFleetTrip(models.Model):
    _name = 'my.fleet.trip'
    _description = 'My Fleet Trip'

    name = fields.Char(string='Trip Name')
    driver_id = fields.Many2one('my.fleet.driver')
    vehicle_id = fields.Many2one('my.fleet.vehicle')
    trip_date = fields.Date(string='Trip Date')
    destination = fields.Char(string='Destination')
    phone_number = fields.Char(string='Phone Number')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('done', 'Done')
    ])

    @api.onchange('driver_id')
    def onchange_driver_id(self):
        if self.driver_id:
            self.phone_number = self.driver_id.phone_number
        else:
            self.phone_number = False

    @api.constrains('driver_id', 'trip_date')
    def _check_driver_trip_date(self):
        for trip in self:
             if trip.driver_id and trip.trip_date:
                 other_trip = self.search([
                     ('driver_id', '=', trip.driver_id.id),
                     ('trip_date', '=', trip.trip_date),
                     ('id', '!=', trip.id)
                 ])
                 if other_trip:
                     raise ValidationError(
                         'This driver is already has a trip on this date! '
                     )
    def action_start_trip(self):
        for trip in self:
            trip.state = 'in_progress'
