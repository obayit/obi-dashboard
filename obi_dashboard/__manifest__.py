# -*- coding: utf-8 -*-
{
    'name': "Obi Dashboard",

    'summary': "Dashbaord Configuration",

    'description': """
Dashbaord Configuration, that will work with react/react native app
    """,

    'author': "Obay Abdelgadir",
    'website': "https://www.github.com/obayit",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/menus.xml',
        'views/dashboard_screeen_views.xml',
        'views/dashboard_view_views.xml',
        'views/dashboard_field_views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

