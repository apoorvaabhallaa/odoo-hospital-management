{
    'name': 'Hospital Management',
    'version': '1.0',
    'category': 'Healthcare',
    'summary': 'Hospital Management System',
    'description': """
        Hospital Management System
        Manage hospital rooms and patient bookings.
    """,
    'author': 'Apoorva',
    'depends': ['base'],
    'data': [
        'security/security/ir.model.access.csv',
        'views/room_views.xml',
        'views/booking_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
