"""Shared setup of the viser viewer used by all demos."""

from __future__ import annotations

import viser


def configure(server: viser.ViserServer, control_width: str = "large") -> None:
    """Set the control panel width and hide the title bar links, the viser logo and the "Share" button."""
    server.gui.configure_theme(control_width=control_width, show_logo=False, show_share_button=False)
