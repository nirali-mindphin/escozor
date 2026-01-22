# -*- coding: utf-8 -*-
# Powered by Mindphin.
# © 2023 Mindphin. (<https://www.mindphin.com>).

{
    'name': 'Base escozor',
    'version': '17.0.1.0',
    'summary': 'Base escozor',
    'description': "Mindphin Extension",
    'license': 'OPL-1',
    'website': 'https://www.mindphin.com',
    'support': 'info@mindphin.com',
    'author': 'Mindphin',
    "company": "Mindphin",
    'depends': ['sale_management', 'website_sale', 'website_helpdesk'],
    'data': [
        'views/submit.xml',
        'views/helpdesk_ticket_views.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            # 'md_escozor/static/src/js/warranty_form.js',
            'md_escozor/static/src/js/helpdesk_order_source.js',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
