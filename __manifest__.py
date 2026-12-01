# -*- coding: utf-8 -*-
{
    'name': 'OD BU Customizations',
    'version': '1.0',
    'category': 'Customizations',
    'summary': 'Contacts menu visibility restriction and custom security controls',
    'author': 'Odoo Decoder',
    'depends': ['base', 'contacts', 'helpdesk'],
    'data': [
        'security/contacts_menu_security.xml',
        'security/security_archive.xml',
        'security/ir.model.access.csv',
        'security/invoicing_readonly_security.xml',
        'views/account_move_views.xml',



    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}