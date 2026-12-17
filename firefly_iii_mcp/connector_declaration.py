"""What Firefly III provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration(
    title="Firefly III",
    capabilities=(
        CapabilityClaim(id="finance", tool="firefly_iii_get_account"),
    ),
    dashboard=DashboardCard(widget_type="firefly_iii", name="Firefly III", category="Lifestyle", icon="piggy-bank", env_prefix="FIREFLY_III"),
)
