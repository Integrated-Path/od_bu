from odoo import _, api, models
from odoo.exceptions import AccessError


def _check_invoicing_readonly(env):
    if not env.su and env.user.has_group("od_bu.group_invoicing_readonly"):
        raise AccessError(
            _("You have read-only access to invoices.")
        )


class AccountMove(models.Model):
    _inherit = "account.move"

    @api.model_create_multi
    def create(self, vals_list):
        _check_invoicing_readonly(self.env)
        return super().create(vals_list)

    def write(self, vals):
        _check_invoicing_readonly(self.env)
        return super().write(vals)

    def unlink(self):
        _check_invoicing_readonly(self.env)
        return super().unlink()


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    @api.model_create_multi
    def create(self, vals_list):
        _check_invoicing_readonly(self.env)
        return super().create(vals_list)

    def write(self, vals):
        _check_invoicing_readonly(self.env)
        return super().write(vals)

    def unlink(self):
        _check_invoicing_readonly(self.env)
        return super().unlink()