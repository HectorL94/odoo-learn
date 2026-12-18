# -*- coding: utf-8 -*-
{
    'name': 'Real Estate',
    'version': '1.0',
    'summary': 'Administrar propiedades inmobiliarias, tutorial de Odoo 20',
    'category':'Real State',
    'depends': ['base'],
    'author': 'Hector Licea',
    'license': 'LGPL-3',
    'application': True,
    'data': [
        #'security/ir.access.csv',
        'views/estate_property_views.xml',
        'views/estate_menus.xml',
    ]

}