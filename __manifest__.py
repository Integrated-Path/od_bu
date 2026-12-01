# -*- coding: utf-8 -*-
{
    'name': 'OD BU Customizations',
    'version': '1.0',
    'category': 'Customizations',
    'summary': 'Contacts menu visibility restriction and custom security controls',
    'author': 'Odoo Decoder',
    'depends': ['base', 'contacts', 'helpdesck'],
    'data': [
        'security/contacts_menu_security.xml',
        'security/security_archive.xml',


    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}