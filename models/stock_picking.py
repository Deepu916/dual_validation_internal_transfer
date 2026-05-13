# -*- coding: utf-8 -*-
from odoo import api, fields, models
from odoo.exceptions import ValidationError


class StockPicking(models.Model):
    _inherit = "stock.picking"

    validate = fields.Boolean()
    uid = fields.Many2one('res.users',default=lambda self: self.env.user.id)
    def action_dual_validation(self):
        if not self.move_ids:
            raise ValidationError("You can’t  validate an empty transfer. Please add some products to move before proceeding.")
        self.validate = True
    def button_validate(self):
        if self.create_uid.id == self.env.user.id or not self.validate:
            raise ValidationError("You are not the second user to validate the transfer")
        else:
            super().button_validate()
