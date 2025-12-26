from odoo import models, fields, api

class InsuranceClaim(models.Model):
    _name = "insurance.claim"
    _description = "Insurance Claim"

    name = fields.Char(string="Claim Reference", required=True, copy=False, default="New")
    customer_id = fields.Many2one("res.partner", string="Customer", required=True)
    policy_number = fields.Char(string="Policy Number")
    date_reported = fields.Date(string="Date Reported", default=fields.Date.context_today)
    damage_description = fields.Text(string="Damage Description")

    amount_claimed = fields.Float(string="Amount Claimed")
    amount_approved = fields.Float(string="Amount Approved")

    state = fields.Selection(
        [
            ("draft", "Reported"),
            ("under_review", "Under Review"),
            ("waiting_docs", "Waiting Documents"),
            ("approved", "Approved"),
            ("rejected", "Rejected"),
            ("paid", "Paid"),
        ],
        string="Status",
        default="draft",
        tracking=True,
    )

    def action_submit_review(self):
        self.state = "under_review"

    def action_request_docs(self):
        self.state = "waiting_docs"

    def action_approve(self):
        self.state = "approved"

    def action_reject(self):
        self.state = "rejected"

    def action_mark_paid(self):
        self.state = "paid"
