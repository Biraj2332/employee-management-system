"""Custom DRF exception handler producing a consistent error envelope."""
from __future__ import annotations

import logging

from rest_framework.views import exception_handler

logger = logging.getLogger(__name__)


def api_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        logger.exception("Unhandled API exception", exc_info=exc)
        return None

    detail = response.data
    if isinstance(detail, dict) and "detail" in detail and len(detail) == 1:
        message = detail["detail"]
        errors = None
    else:
        message = "Validation failed."
        errors = detail

    response.data = {
        "success": False,
        "status_code": response.status_code,
        "message": str(message) if not isinstance(message, dict) else "Error",
        "errors": errors,
    }
    return response
