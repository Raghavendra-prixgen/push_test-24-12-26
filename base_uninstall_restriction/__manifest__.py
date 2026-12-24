{
    'name': 'Base Uninstall Restriction',
    'version': '18.0.0.11211221',
    'summary': 'Allows administrators to prevent specific modules from being uninstalled.',
    'description': """
        This module provides a configuration screen where administrators can
        select modules that should be protected from uninstallation. This helps
        prevent accidental removal of critical or core custom modules.
    """,
    'author': 'Prixgen Tech Solutions Pvt. Ltd.',
    'website': 'https://www.prixgen.com',   
    'company': 'Prixgen Tech Solutions Pvt. Ltd.',
    'category': 'Technical Settings',     
    'depends': ['base','mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/uninstall_restriction_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}