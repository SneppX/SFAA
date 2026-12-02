"""Legacy repository tooling retained for backward compatibility."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("sfaa")
except PackageNotFoundError:
    __version__ = "0.2.0"
