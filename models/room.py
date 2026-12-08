
from odoo import models, fields


class HospitalRoom(models.Model):
    _name = 'hospital.room'
    _description = 'Hospital Room'

    name = fields.Char(
        string='Room Number',
        required=True
    )

    room_type = fields.Selection([
        ('general', 'General'),
        ('private', 'Private'),
        ('icu', 'ICU'),
    ], string='Room Type', required=True)

    capacity = fields.Integer(
        string='Capacity',
        default=1
    )

    rent = fields.Float(
        string='Room Rent'
    )

    is_available = fields.Boolean(
        string='Available',
        default=True
    )
