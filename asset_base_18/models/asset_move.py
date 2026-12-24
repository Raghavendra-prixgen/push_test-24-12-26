# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
import string
from odoo.exceptions import ValidationError
import copy

class BtAssetMove(models.Model):
    _name = "bt.asset.move"
    _description = "Asset Move"
    _inherit = ['mail.thread', 'mail.activity.mixin'] 
    
    y_name = fields.Char(string='Name', default="New", copy=False)
    y_from_loc_id = fields.Many2one('bt.asset.location', string='From Location')
    # asset_id = fields.Many2one('bt.asset', string='Asset', copy=False)
    y_asset_id = fields.Many2one('account.asset', string='Asset', copy=False)
    y_to_loc_id = fields.Many2one('bt.asset.location', string='To Location')
    y_state = fields.Selection([
            ('draft', 'Draft'),
            ('done', 'Done')], string='State', default='draft', copy=False)
    
    @api.model
    def create(self, vals):
        if vals.get('y_name', 'New') == 'New':
            vals['y_name'] = self.env['ir.sequence'].next_by_code('bt.asset.move') or 'New'
        result = super(BtAssetMove, self).create(vals)
        if vals.get('y_from_loc_id', False) or vals.get('y_to_loc_id', False):
            if result.y_from_loc_id == result.y_to_loc_id:
                raise ValidationError(_("From location and to location must be different."))
        if vals.get('y_asset_id',False):
            if result.y_asset_id.y_current_loc_id != result.y_from_loc_id:
                raise ValidationError(_("Current location and from location must be same while creating asset."))
        return result
    
    # @api.multi
    def write(self, vals):
        result = super(BtAssetMove, self).write(vals)
        if vals.get('y_from_loc_id', False) or vals.get('y_to_loc_id', False):
            for move in self:
                if move.y_from_loc_id == move.y_to_loc_id:
                    raise ValidationError(_("From location and to location must be different."))
        if vals.get('y_asset_id',False):
            for asset_obj in self:
                if asset_obj.y_asset_id.y_current_loc_id != asset_obj.y_from_loc_id:
                    raise ValidationError(_("Current location and from location must be same while creating asset."))
        return result
    
    # @api.multi
    def action_move(self):
        for move in self:
            move.y_asset_id.y_current_loc_id = move.y_to_loc_id and move.y_to_loc_id.id or False
            move.y_state = 'done'
        return True
    
# vim:expandtab:smartindent:tabstop=2:softtabstop=2:shiftwidth=2: