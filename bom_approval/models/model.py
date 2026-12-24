from odoo import models, fields, api, _
from odoo.exceptions import AccessError, UserError, ValidationError
from lxml import etree
import simplejson 
import json

class MrpBom(models.Model):
    _inherit = 'mrp.bom'

    status = fields.Selection([('draft','Open'),('released','Released')],default='draft', string="Status", readonly=True,copy=False,tracking=True)

    def action_bom_approval(self):
        self.write({'status': 'released'})

    def action_draft(self):
        self.write({'status':'draft'})

class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    def _check_bom_status(self, bom):
        if bom and bom.status != 'released':
            raise UserError(_(
                "You cannot use the Bill of Materials for '%s' because it is not in an 'Released' state (current state: %s)."
            ) % (bom.product_tmpl_id.display_name, bom.status))

    @api.onchange('bom_id')
    def _onchange_bom_id(self):
        if self.bom_id:
            self._check_bom_status(self.bom_id)
            
    @api.model
    def create(self, vals):
        res = super(MrpProduction, self).create(vals)
        if vals.get('bom_id'):
            if res.bom_id:
                self._check_bom_status(res.bom_id)
        return res

    def write(self, vals):
        res = super(MrpProduction, self).write(vals)
        if vals.get('bom_id'):
            if self.bom_id:
                self._check_bom_status(self.bom_id)
        return res
