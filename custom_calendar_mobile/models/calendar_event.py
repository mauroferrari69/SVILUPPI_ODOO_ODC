from odoo import api, fields, models


class CalendarEvent(models.Model):
    _inherit = "calendar.event"

    primary_partner_phone = fields.Char(
        string="Telefono cliente",
        compute="_compute_primary_partner_details",
    )
    primary_partner_address = fields.Text(
        string="Indirizzo cliente",
        compute="_compute_primary_partner_details",
    )
    preview_html = fields.Html(
        string="Contenuto anteprima",
        sanitize=True,
    )

    @api.depends("partner_ids", "partner_ids.phone",
                 "partner_ids.street", "partner_ids.street2",
                 "partner_ids.city", "partner_ids.zip",
                 "partner_ids.state_id", "partner_ids.country_id")
    def _compute_primary_partner_details(self):
        for event in self:
            partner = event.partner_ids[:1]
            event.primary_partner_phone = partner.phone or False
            event.primary_partner_address = "\n".join(
                value for value in (
                    partner.street,
                    partner.street2,
                    " ".join(filter(None, (partner.zip, partner.city))),
                    partner.state_id.name,
                    partner.country_id.name,
                ) if value
            ) or False
