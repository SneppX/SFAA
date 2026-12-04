"""Public Python SDK for Skills for All AI."""

from importlib.metadata import PackageNotFoundError, version

from .api import CatalogEntry, CatalogFormatError, SFAA
from .export import export_agent, export_agent_context, export_copilot_agent, export_copilot_skill, export_skill

try:
    __version__ = version("sfaa")
except PackageNotFoundError:
    __version__ = "0.2.0"

__all__ = [
    "CatalogEntry",
    "CatalogFormatError",
    "SFAA",
    "__version__",
    "export_agent",
    "export_agent_context",
    "export_copilot_agent",
    "export_copilot_skill",
    "export_skill",
]
