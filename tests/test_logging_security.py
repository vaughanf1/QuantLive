"""Do not include local variable values in production exception logs."""
from unittest.mock import patch

from app.utils.logging import setup_logging


def test_exception_diagnostics_disabled_for_both_formats():
    for json_output in (False, True):
        with (patch("app.utils.logging.logger") as logger,
              patch("app.utils.logging.logging.basicConfig"),
              patch("app.utils.logging.logging.getLogger")):
            setup_logging(json_output=json_output)
            assert logger.add.call_args.kwargs["diagnose"] is False
            assert logger.add.call_args.kwargs["backtrace"] is False
