# -*- coding: utf-8 -*-
{
    'name': 'Asset Base -- 18.0.0.56567',
    'version': '18.0.0.1',
    'summary': 'Asset Management',
    'license':'AGPL-3',
    'description': """
     Asset management is to manage assets owned by an organization.
""",
    'module_type':'official',
    'author': 'Prixgen Tech Solutions Pvt. Ltd.',
    'company': 'Prixgen Tech Solutions Pvt. Ltd.',
    'website': 'https://www.prixgen.com',
    'App origin':'Base',
    'depends': ['base','mail','account_asset'],
    'images': ['static/description/banner.jpg'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/asset_sequence.xml',
        'views/asset_view.xml',
        'views/asset_move_view.xml',
        # 'data/assets_report.xml',
             
             ],
    
}


