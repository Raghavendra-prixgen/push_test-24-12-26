# -*- coding: utf-8 -*-
from odoo import models, fields

class UninstallRestriction(models.Model):
    """
    This model stores the list of modules that are protected
    from being uninstalled.
    """
    _name = 'uninstall.restriction'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Uninstall Restriction'

    # Using delegate=True is a great Odoo trick. It makes this model
    # behave like an 'ir.module.module' record, inheriting its fields
    # like 'name', 'shortdesc', etc., which simplifies the view definition.
    module_id = fields.Many2one(
        'ir.module.module',
        string='Module',
        required=True,
        delegate=True,
        ondelete='cascade',
        help="Select a module to prevent its uninstallation.",tracking=True
    )

    # Adding a unique constraint to avoid duplicate entries
    _sql_constraints = [
        ('module_id_unique', 'unique(module_id)', 'This module is already in the restriction list.')
    ]