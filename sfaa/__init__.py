"""Public Python SDK for Skills for All AI."""

from importlib.metadata import PackageNotFoundError, version

from .api import CatalogEntry, SFAA

try:
    __version__ = version("sfaa")
except PackageNotFoundError:
    __version__ = "0.2.0"

__all__ = ["CatalogEntry", "SFAA", "__version__"]
