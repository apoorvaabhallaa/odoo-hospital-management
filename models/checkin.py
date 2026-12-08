
from odoo import models, fields


class HospitalCheckin(models.Model):
    _name = 'hospital.checkin'
    _description = 'Hospital Check-in History'
    _order = 'checkin_datetime desc, id desc'

    name = fields.Char(
        string='Reference',
        default='Check-in Record',
        required=True
    )

    booking_id = fields.Many2one(
        'hospital.booking',
        string='Patient Booking',
        required=True,
        ondelete='cascade'
    )

    checkin_datetime = fields.Datetime(
        string='Check In Date & Time',
        required=True,
        default=fields.Datetime.now
    )

    checkout_datetime = fields.Datetime(
        string='Check Out Date & Time'
    )
