from markupsafe import Markup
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

    def _log_archive_change(self, active_value):
        if self.env.su:
            return
        user_name = self.env.user.name
        if active_value is False:
            body = Markup(_("Record archived by <b>%s</b>.")) % user_name
        elif active_value is True:
            body = Markup(_("Record unarchived by <b>%s</b>.")) % user_name
        else:
            return

        for record in self:
            if hasattr(record, "message_post"):
                record.message_post(
                    body=body,
                    subtype_xmlid="mail.mt_note",
                )

    def write(self, vals):
        has_active = "active" in vals
        active_val = vals.get("active") if has_active else None
        self._check_archive_permission(vals)
        res = super().write(vals)
        if has_active and res:
            self._log_archive_change(active_val)
        return res


class ResPartner(models.Model):
    _name = "res.partner"
    _inherit = ["res.partner", "od_bu.archive.access.mixin"]


class HelpdeskTicket(models.Model):
    _name = "helpdesk.ticket"
    _inherit = ["helpdesk.ticket", "od_bu.archive.access.mixin"]