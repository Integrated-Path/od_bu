from odoo import _, models
from odoo.exceptions import AccessError


class ArchiveAccessMixin(models.AbstractModel):
    _name = "od_bu.archive.access.mixin"
    _description = "Archive and Unarchive Access Check"

    def _check_archive_permission(self, vals):
        if "active" in vals and not self.env.su:
            if not self.env.user.has_group("od_bu.group_allow_archive_records"):
                raise AccessError(
                    _("You do not have permission to archive or unarchive %s records.")
                    % self._description
                )

    def write(self, vals):
        self._check_archive_permission(vals)
        return super().write(vals)


class ResPartner(models.Model):
    _name = "res.partner"
    _inherit = ["res.partner", "od_bu.archive.access.mixin"]


class HelpdeskTicket(models.Model):
    _name = "helpdesk.ticket"
    _inherit = ["helpdesk.ticket", "od_bu.archive.access.mixin"]