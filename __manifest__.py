# -*- coding: utf-8 -*-
{
    'name': 'OD BU Customizations',
    'version': '19.0.1.0.0',
    'category': 'Customizations',
    'summary': 'Contacts menu visibility restriction and custom security controls',
    'author': 'Odoo Decoder',
    'depends': ['base', 'contacts'],
    'data': [
        'security/contacts_menu_security.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}