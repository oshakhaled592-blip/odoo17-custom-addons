from odoo import models, fields

class Owner(models.Model):
    _name = "owner"

    name = fields.Char()
    phone = fields.Char()
    address = fields.Char()
    property_ids = fields.One2many('property', 'owner_id')

    _sql_constraints = [
        ("unique_name", 'unique("name")', 'This name already exists!')
    ]