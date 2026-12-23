from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    g2p_pbms_staff_portal_api_url = fields.Char(string="G2P Staff Portal API URL", config_parameter="g2p_pbms.staff_portal_api_url")
    g2p_bridge_api_url = fields.Char(string="G2P Bridge Partner API URL", config_parameter="g2p_pbms.g2p_bridge_api_url")

    g2p_document_store = fields.Many2one(
        "storage.backend",
        string="G2P Documents Store",
        config_parameter="g2p_pbms.document_store",
    )

    partner_id = fields.Char(
        "PBMS Partner ID",
        default="PBMS",
        config_parameter="g2p_pbms.partner_id",
    )
    signing_key_path = fields.Char(
        "PBMS Signing Key Path",
        config_parameter="g2p_pbms.signing_key_path",
    )
    signing_key_password = fields.Char(
        "PBMS Signing Key Password",
        config_parameter="g2p_pbms.signing_key_password",
    )
