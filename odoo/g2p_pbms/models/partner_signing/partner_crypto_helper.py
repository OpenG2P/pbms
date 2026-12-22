import asyncio
import logging
import os

from odoo import api, models
from odoo.exceptions import UserError
from openg2p_fastapi_common.crypto import CryptoFactory

_logger = logging.getLogger(__name__)


class G2PPartnerCryptoHelper(models.AbstractModel):
    _name = "g2p.partner.crypto.helper"
    _description = "G2P Partner Crypto Helper"

    @api.model
    def partner_id(self):
        configured = self.env["ir.config_parameter"].sudo().get_param("g2p_pbms.partner_id")
        return (os.environ.get("PBMS_PARTNER_ID") or configured or "PBMS").strip() or "PBMS"

    @api.model
    def create_jwt_token(self, payload):
        """Sign ``payload`` with fastapi-common. Fail closed."""
        path = self._signing_key_path()
        if not path:
            raise UserError("PBMS signing key path is not configured.")
        try:
            signature = asyncio.run(
                self._crypto_helper().create_jwt_token(payload, include_payload=False)
            )
        except Exception as exc:
            _logger.exception("Could not sign PBMS partner request")
            raise UserError("Could not sign the PBMS partner request.") from exc
        if not signature:
            raise UserError("PBMS partner request signature is empty.")
        return signature

    @api.model
    def _crypto_helper(self):
        return CryptoFactory.build(
            backend=os.environ.get("CRYPTO_BACKEND") or "local",
            signing_key_path=self._signing_key_path() or None,
            signing_key_password=self._signing_key_password() or None,
            signing_key_kid=os.environ.get("CRYPTO_SIGNING_KEY_KID") or None,
            signing_algorithm=os.environ.get("CRYPTO_SIGNING_ALGORITHM") or "RS256",
        )

    @api.model
    def _signing_key_path(self):
        return (
            os.environ.get("CRYPTO_SIGNING_KEY_PATH")
            or self.env["ir.config_parameter"].sudo().get_param("g2p_pbms.signing_key_path")
            or ""
        ).strip()

    @api.model
    def _signing_key_password(self):
        password = os.environ.get("CRYPTO_SIGNING_KEY_PASSWORD")
        if password is None:
            password = self.env["ir.config_parameter"].sudo().get_param(
                "g2p_pbms.signing_key_password"
            ) or ""
        return password
