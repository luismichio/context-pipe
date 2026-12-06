# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Luis Kobayashi. All rights reserved.
import asyncio
import sys
from unittest.mock import patch

import pytest

if sys.platform != "win32":
    # Use ThreadedChildWatcher to prevent asyncio.run() subprocess deadlocks in pytest on Unix/Linux
    asyncio.get_event_loop_policy().set_child_watcher(asyncio.ThreadedChildWatcher())


@pytest.fixture(autouse=True)
def _disable_live_pypi_update_check(request):
    """Prevent inject_hooks tests from making live PyPI network calls."""
    if "check_for_updates" in request.node.name:
        yield
        return
    with patch("context_pipe.onboarding.check_for_updates", return_value=""):
        yield
