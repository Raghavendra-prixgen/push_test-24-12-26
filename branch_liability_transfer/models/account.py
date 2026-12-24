from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError

class AccountAccount(models.Model):
    _inherit = 'account.account'

    y_is_intra_branch_account = fields.Boolean(default=False,copy=False,string="Intra Branch")

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    y_branch_transfer_account_id = fields.Many2one('account.account', string="Inter Branch Transfer", readonly=False,
        check_company=True,
        domain=[
            ('reconcile', '=', True),
            ('account_type', '=', 'asset_current'),
            ('deprecated', '=', False),
        ])

    def set_values(self):
        super(ResConfigSettings,self).set_values()
        self.env['ir.config_parameter'].sudo().set_param('blt.y_branch_transfer_account_id',self.y_branch_transfer_account_id.id)

    @api.model
    def get_values(self):
        res = super(ResConfigSettings, self).get_values()
        params = self.env['ir.config_parameter'].sudo()
        res.update(
            y_branch_transfer_account_id = int(params.get_param('blt.y_branch_transfer_account_id')) or False,
        )
        return res

class AccountMove(models.Model):
    _inherit = 'account.move'

    y_branch_liability_transfer_id = fields.Many2one('barnch.liability.transfer')
    y_branch_liability_ids = fields.One2many('barnch.liability.transfer','y_account_move_id')

    def _post(self, soft=False):
        res = super(AccountMove,self)._post(soft)
        if self.y_branch_liability_ids:
            account_move_id = self.y_branch_liability_ids.y_related_branch_liabilty_transfer_id.mapped('y_account_move_id')
            if account_move_id:
                account_move_id._post(soft=False)
            else:
                raise ValidationError("A second interbranch recon journal entry not posted")

        return res

class BarnchLiabilityTransfer(models.Model):
    _name = "barnch.liability.transfer"
    _inherit = ['mail.thread', 'mail.activity.mixin','analytic.mixin']
    _description = "Inter Branch Transfer"
    _rec_name = 'y_name'

    def default_date(self):
        return fields.Date.context_today(self)

    y_name = fields.Char(string="Name",tracking=True,default='Draft',copy=False)
    y_journal_id = fields.Many2one('account.journal',string="Journal",tracking=True)
    y_destination_journal_id = fields.Many2one('account.journal',string="Destination Journal",tracking=True)
    y_from_branch_account_id = fields.Many2one('account.account',string="Account",tracking=True)
    y_to_branch_account_id = fields.Many2one('account.account',string="Destination Account",tracking=True)
    y_payment_type = fields.Selection([('outbound','Send'),('inbound','Receive')],string="Payment Type",default="outbound",tracking=True)
    y_currency_id = fields.Many2one(
        comodel_name='res.currency',
        string='Currency',
        compute='_compute_currency_id', store=True, readonly=False, precompute=True)
    y_amount = fields.Monetary(currency_field='y_currency_id',string="Amount",tracking=True)
    y_date = fields.Date(string="Date",tracking=True,default=default_date,copy=False)
    y_ref = fields.Char(string="Memo",tracking=True,copy=False)
    y_state = fields.Selection([('draft','Draft'),('posted','Posted'),('cancel','Cancelled')],string="State",default="draft",tracking=True,copy=False)
    y_account_move_id = fields.Many2one('account.move',copy=False,ondelete='restrict')
    # y_account_move_ids = fields.One2many('account.move','y_branch_liability_transfer_id')
    y_company_id = fields.Many2one('res.company',related="y_journal_id.company_id",store=True,string="Company")
    y_related_branch_liabilty_transfer_id = fields.Many2one('barnch.liability.transfer',string="Related Branch Transfer")

    @api.depends('y_journal_id')
    def _compute_currency_id(self):
        for pay in self:
            pay.y_currency_id = pay.y_journal_id.currency_id or pay.y_journal_id.company_id.currency_id

    def _create_branch_internal_transfer_payment(self,payment_type,branch_liablity_account_id):
        for liablity in self:        
            account_move_obj = liablity.env['account.move']
            paired_liablity = liablity.env['barnch.liability.transfer'].create({
                'y_name': liablity.y_destination_journal_id.y_name_sequence_id.next_by_id(),
                'y_journal_id': liablity.y_destination_journal_id.id,
                'y_destination_journal_id': liablity.y_journal_id.id,
                'y_from_branch_account_id': liablity.y_to_branch_account_id.id,
                'y_to_branch_account_id': liablity.y_from_branch_account_id.id,
                'y_payment_type': payment_type == 'outbound' and 'inbound' or 'outbound',
                'y_account_move_id': None,
                'y_ref': liablity.y_ref,
                'y_date': liablity.y_date,
                'y_amount':liablity.y_amount,
                'analytic_distribution':liablity.analytic_distribution,
                'y_related_branch_liabilty_transfer_id':liablity.id,
            })

            debit_account_id = liablity.y_to_branch_account_id.id if payment_type == 'outbound' else branch_liablity_account_id.id
            credit_account_id = branch_liablity_account_id.id if payment_type == 'outbound' else liablity.y_to_branch_account_id.id

            account_move_id = account_move_obj.create({
                    'name': liablity.y_destination_journal_id.y_name_sequence_id.next_by_id(),
                    'move_type': 'entry',
                    'ref': liablity.y_ref,
                    'date': liablity.y_date,
                    'journal_id': liablity.y_destination_journal_id.id,
                    'y_branch_liability_transfer_id':paired_liablity.id,
                    'line_ids': [
                        (0, 0, {
                            'account_id': liablity.y_to_branch_account_id.id,
                            'name': "Inter Branch Transfer to {}".format(liablity.y_journal_id.name),
                            'debit': liablity.y_amount,
                            'company_id':liablity.y_company_id.id,
                            'analytic_distribution':liablity.analytic_distribution,
                        }),
                        (0, 0, {
                            'account_id': branch_liablity_account_id.id,
                            'name': "Inter Branch Transfer {} {} - {} - {}".format(liablity.y_currency_id.symbol,liablity.y_amount,liablity.y_company_id.name,liablity.y_date),
                            'credit': liablity.y_amount,
                            'company_id':liablity.y_company_id.id,
                            'analytic_distribution':liablity.analytic_distribution,
                        })],
                    })            
            paired_liablity.write({'y_account_move_id':account_move_id.id,'y_name':account_move_id.name,'y_state':'posted'}) 
            # paired_liablity.y_account_move_id._post(soft=False)
            body = _("This Interbranch recon has been created from:") + liablity._get_html_link()
            paired_liablity.message_post(body=body)
            body = _("A second Interbranch recon has been created:") + paired_liablity._get_html_link()
            liablity.message_post(body=body)

    def action_post(self):
        account_move_obj = self.env['account.move']
        branch_liablity_account_id = self.env['account.account'].browse(int(self.env['ir.config_parameter'].sudo().get_param('blt.y_branch_transfer_account_id')))
        if not branch_liablity_account_id:
            raise UserError("Inter Branch Transfer Not Configured...!")
        
        send_jounal_sequence_id = self.y_journal_id.y_name_sequence_id
        if not send_jounal_sequence_id:
            raise UserError(" Sequence Not Mapped for {} Journal".format(self.y_journal_id.name))
        
        receive_jounal_sequence_id = self.y_destination_journal_id.y_name_sequence_id
        if not receive_jounal_sequence_id:
            raise UserError(" Sequence Not Mapped for {} Journal ".format(self.y_destination_journal_id.name))

        debit_account_id = branch_liablity_account_id.id if self.y_payment_type == 'outbound' else self.y_from_branch_account_id.id
        credit_account_id = self.y_from_branch_account_id.id if self.y_payment_type == 'outbound' else branch_liablity_account_id.id
        account_move_id = account_move_obj.create({
                    'name': send_jounal_sequence_id.next_by_id(),
                    'move_type': 'entry',
                    'ref': self.y_ref,
                    'date': self.y_date,
                    'journal_id': self.y_journal_id.id,
                    'y_branch_liability_transfer_id':self.id,
                    'line_ids': [(0, 0, {'account_id': credit_account_id,
                                         'name': "Inter Branch Transfer from {}".format(self.y_journal_id.name),
                                         'credit': self.y_amount,
                                         'company_id':self.y_company_id.id,
                                         'analytic_distribution':self.analytic_distribution,
                                    }),
                                (0, 0, {'account_id':debit_account_id,
                                        'name': "Inter Branch Transfer {} {} - {} - {}".format(self.y_currency_id.symbol,self.y_amount,self.y_company_id.name,self.y_date),
                                        'debit': self.y_amount,
                                        'company_id':self.y_company_id.id,
                                        'analytic_distribution':self.analytic_distribution,
                                    }),
                                ]})
        self.write({'y_account_move_id':account_move_id.id,'y_name':account_move_id.name,'y_state':'posted'})
        self._create_branch_internal_transfer_payment(self.y_payment_type,branch_liablity_account_id)
        # self.y_account_move_id._post(soft=False)

    def action_cancel(self):
        self.y_account_move_id.button_cancel()
        self.write({'y_state':'cancel'})

    def button_open_journal_entry(self):
        action = {
            'name': _("Journal Entry"),
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'context': {'create': False},
            'view_mode': 'form',
            'res_id': self.y_account_move_id.id,
        }
        return action