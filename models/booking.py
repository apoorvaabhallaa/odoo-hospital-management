
from odoo import models, fields, api
from odoo.exceptions import UserError, ValidationError
class HospitalBooking(models.Model):
    _name = 'hospital.booking'
    _description = 'Hospital Patient Booking'

    patient_name = fields.Char(
        string='Patient Name',
        required=True
    )

    patient_age = fields.Integer(
        string='Patient Age'
    )

    patient_phone = fields.Char(
        string='Patient Phone'
    )

    room_id = fields.Many2one(
        'hospital.room',
        string='Room',
        required=True
    )

    booking_date = fields.Date(
        string='Booking Date',
        default=fields.Date.today
    )

    checkin_datetime = fields.Datetime(
        string='Check In Date & Time',
        readonly=True
    )

    checkout_datetime = fields.Datetime(
        string='Check Out Date & Time',
        readonly=True
    )

    discharge_date = fields.Date(
        string='Discharge Date',
        readonly=True
    )

    # ONE2MANY RELATIONSHIP
    checkin_line_ids = fields.One2many(
        'hospital.checkin',
        'booking_id',
        string='Check-in History'
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('discharged', 'Discharged'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft')

    # Validate room availability
    @api.constrains('room_id')
    def _check_room_availability(self):
        for record in self:
            if record.room_id and not record.room_id.is_available:
                raise ValidationError(
                    "This room is already occupied. "
                    "Please select another available room."
                )

    # CHECK IN
    def action_checkin(self):
        for record in self:

            if record.state != 'draft':
                raise UserError(
                    "Only draft bookings can be checked in."
                )

            if not record.room_id:
                raise UserError(
                    "Please select a room before Check In."
                )

            if not record.room_id.is_available:
                raise UserError(
                    "This room is already occupied. "
                    "Please select another available room."
                )

            checkin_time = fields.Datetime.now()

            # Mark room occupied
            record.room_id.write({
                'is_available': False
            })

            # Create One2many child record
            self.env['hospital.checkin'].create({
                'name': 'Check-in - ' + record.patient_name,
                'booking_id': record.id,
                'checkin_datetime': checkin_time,
            })

            # Update booking
            record.write({
                'checkin_datetime': checkin_time,
                'state': 'confirmed'
            })

    # CHECK OUT
    def action_checkout(self):
        for record in self:

            if record.state != 'confirmed':
                raise UserError(
                    "Only confirmed bookings can be checked out."
                )

            checkout_time = fields.Datetime.now()

            # Find latest open check-in record
            checkin_record = self.env['hospital.checkin'].search([
                ('booking_id', '=', record.id),
                ('checkout_datetime', '=', False)
            ], order='id desc', limit=1)

            if not checkin_record:
                raise UserError(
                    "No active check-in history found."
                )

            # Update child record
            checkin_record.write({
                'checkout_datetime': checkout_time
            })

            # Make room available
            if record.room_id:
                record.room_id.write({
                    'is_available': True
                })

            # Update booking
            record.write({
                'checkout_datetime': checkout_time,
                'discharge_date': fields.Date.today(),
                'state': 'discharged'
            })
