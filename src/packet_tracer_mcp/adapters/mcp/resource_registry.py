"""
MCP Resources registry.

Defines static resources that the LLM can query.
"""

from __future__ import annotations
import json
from mcp.server.mcpserver import MCPServer

from ...infrastructure.catalog.devices import ALL_MODELS
from ...infrastructure.catalog.cables import CABLE_TYPES
from ...infrastructure.catalog.aliases import MODEL_ALIASES
from ...infrastructure.catalog.templates import list_templates
from ...shared.constants import CAPABILITIES


def register_resources(mcp: MCPServer) -> None:
    """Register all resources on the MCP server."""

    @mcp.resource("pt://catalog/devices")
    def resource_device_catalog() -> str:
        """Complete catalog of devices available in Packet Tracer."""
        catalog = {}
        for name, model in ALL_MODELS.items():
            catalog[name] = {
                "display_name": model.display_name,
                "category": model.category,
                "ports": [p.full_name for p in model.ports],
            }
        return json.dumps(catalog, indent=2, ensure_ascii=False)

    @mcp.resource("pt://catalog/cables")
    def resource_cable_catalog() -> str:
        """Cable types available in Packet Tracer."""
        return json.dumps(CABLE_TYPES, indent=2, ensure_ascii=False)

    @mcp.resource("pt://catalog/aliases")
    def resource_aliases() -> str:
        """Common aliases for device models."""
        return json.dumps(MODEL_ALIASES, indent=2, ensure_ascii=False)

    @mcp.resource("pt://catalog/templates")
    def resource_templates() -> str:
        """Available topology templates with description."""
        templates = list_templates()
        data = []
        for t in templates:
            data.append({
                "name": t.name,
                "key": t.key.value,
                "description": t.description,
                "routers": f"{t.min_routers}-{t.max_routers}",
                "default_routing": t.default_routing.value,
                "tags": list(t.tags),
            })
        return json.dumps(data, indent=2, ensure_ascii=False)

    @mcp.resource("pt://capabilities")
    def resource_capabilities() -> str:
        """Capabilities and version of the MCP server."""
        return json.dumps(CAPABILITIES, indent=2, ensure_ascii=False)
