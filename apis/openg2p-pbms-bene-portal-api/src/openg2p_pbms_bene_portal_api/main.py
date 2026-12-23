#!/usr/bin/env python3

# ruff: noqa: I001, E402

from .config import Settings

Settings.get_config()

from iam_core.models.enum import ApplicationType
from iam_core.user_auth.app import Initializer as IAMInitializer
from iam_core.user_auth.middleware import ValidateAndRefreshTokenMiddleware
from openg2p_fastapi_common.ping import PingInitializer

from .app import Initializer

IAMInitializer()
initializer = Initializer()
PingInitializer()

app = initializer.return_app()
app.add_middleware(
    ValidateAndRefreshTokenMiddleware,
    application_types=[ApplicationType.BENEFICIARY.value],
)

if __name__ == "__main__":
    initializer.main()
