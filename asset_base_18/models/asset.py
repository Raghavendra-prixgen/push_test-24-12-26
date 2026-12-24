from odoo import api, fields, tools, models, _
from odoo.exceptions import ValidationError
from odoo import tools
import string
# import pdb


class AssetGroup(models.Model):
    _inherit = "account.asset.group"

    y_asset_group_seq = fields.Many2one('ir.sequence',string="Sequence")



class InsuranceType(models.Model):
    _name = "insurance.type"
    _rec_name = "y_name"

    y_name = fields.Char(string="Name")

class AccountAsset(models.Model):
    _inherit = 'account.asset'

    y_asset_code = fields.Char(string='Asset Code',store=True)
    y_annual_policy_amount = fields.Float(string="Annual Policy")
    y_policy_number = fields.Char(string="Policy Number")
    y_insurance_type = fields.Many2one('insurance.type',string="Inurance Type")
    y_policy_coverage = fields.Float(string="Policy Coverage")

    y_current_loc_id = fields.Many2one('bt.asset.location', string="Asest Location")
    y_model_name = fields.Char(string='Model Name')
    y_manufacturer = fields.Char(string='Manufacturer')
    y_warranty_start = fields.Date(string='Warranty Start')
    y_warranty_end = fields.Date(string='Warranty End')
    y_custodian = fields.Many2one('res.partner',string='Custodian')
    y_state = fields.Selection([('model', 'Model'), ('draft', 'Draft'), ('open', 'Running'), ('paused', 'On Hold'), ('close', 'Closed'),('active', 'Active'),
            ('scrapped', 'Scrapped')], 'Status', copy=False, default='draft')

    @api.model
    def create(self, vals):
        if not self._context.get('import_file'):
            sequence =  vals.get('asset_group_id')
            sequence_type = self.env['account.asset.group'].browse(sequence)
            if sequence_type:
                if not sequence_type.y_asset_group_seq:
                    raise ValidationError(_("Please map sequence in asset group"))
                vals['y_asset_code'] = sequence_type.y_asset_group_seq.next_by_id()
        lot = super(AccountAsset, self).create(vals)
        if not self._context.get('import_file'):
            lot.message_post(body=_("Asset %s created with asset code %s")% (lot.name,lot.y_asset_code))
        return lot
            
    def write(self, vals):
        """ Update asset code if asset group changed """
        res = super(AccountAsset, self).write(vals)
        if not self._context.get('import_file') and vals.get('asset_group_id'):
            for rec in self:
                sequence_type = rec.asset_group_id
                if sequence_type and not rec.y_asset_code:
                    if not sequence_type.y_asset_group_seq:
                        raise ValidationError(_("Please map sequence in asset group"))
                    rec.y_asset_code = sequence_type.y_asset_group_seq.next_by_id()
                    rec.message_post(body=_("Asset code updated to %s based on new asset group") % rec.y_asset_code)
        return res
    
    # @api.multi
    def action_move_vals(self):
        for asset in self:
            location_obj = self.env['bt.asset.location'].search([('y_default_scrap','=',True)])
            if not location_obj:
                raise Warning(_("Please set scrap location first"))
            move_vals = {
                'y_from_loc_id' : asset.y_current_loc_id.id,
                'y_asset_id' : asset.id,
                'y_to_loc_id' : location_obj.id
                }
            asset_move = self.env['bt.asset.move'].create(move_vals)
            asset_move.action_move()
            asset.y_current_loc_id = location_obj.id
            asset.y_state = 'scrapped'
            if asset.y_state == 'scrapped':
                asset.message_post(body=_("Scrapped"))
        return True

class BtAssetLocation(models.Model):   
    _name = "bt.asset.location"
    _description = "Asset Location"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'y_name'
    
    y_name = fields.Char(string='Name',tracking=True)
    y_new_asset_ids = fields.One2many('account.asset','y_current_loc_id', string='Assets')
    y_default = fields.Boolean('Default', copy=False,tracking=True)
    y_default_scrap = fields.Boolean('Scrap',tracking=True)
    active = fields.Boolean(default=True)
    
    @api.model
    def create(self, vals):
        result = super(BtAssetLocation, self).create(vals)
        obj = self.env['bt.asset.location'].search([('y_default','=',True)])
        asset_obj = self.env['bt.asset.location'].search([('y_default_scrap','=',True)])
        if len(obj) > 1 or len(asset_obj) > 1:
            raise ValidationError(_("Default location have already set."))
        return result
    
    # @api.multi
    def write(self, vals):
        res = super(BtAssetLocation, self).write(vals)
        obj = self.env['bt.asset.location'].search([('y_default','=',True)])
        asset_obj = self.env['bt.asset.location'].search([('y_default_scrap','=',True)])
        if len(obj) > 1 or len(asset_obj) > 1:
            raise ValidationError(_("Default location have already set."))
        return res
