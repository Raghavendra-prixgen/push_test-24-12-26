# -*- coding: utf-8 -*-
from odoo import models, api, _
from odoo.exceptions import UserError

class IrModuleModule(models.Model):
    _inherit = 'ir.module.module'

    def button_uninstall(self):
        """
        Overrides the uninstall button action to prevent uninstallation
        of modules listed in the 'uninstall.restriction' model.
        """
        # Get the technical names of all restricted modules in a single query for efficiency.
        restricted_module_names = self.env['uninstall.restriction'].search([]).mapped('module_id.name')

        # Check if any of the modules being uninstalled are in the restricted list.
        # 'self' is the recordset of modules the user is trying to uninstall.
        for module in self:
            if module.name in restricted_module_names:
                # If a module is restricted, raise an error and stop the process.
                raise UserError(_(
                    "Uninstall Restricted!\n\n"
                    "The module '%s' (%s) is protected from uninstallation.\n\n"
                    "To uninstall it, please remove it from the configuration at "
                    "Settings > Technical > Security > Uninstall Restrictions.",
                    module.shortdesc, module.name
                ))

        # If the loop completes without finding any restricted modules,
        # proceed with the original uninstall process.
        return super(IrModuleModule, self).button_uninstall()