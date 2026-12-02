"""Build hook that bundles canonical repository catalog data into wheels."""

from pathlib import Path
import shutil

from setuptools import setup
from setuptools.command.build_py import build_py

ROOT = Path(__file__).parent
BUNDLED_DIRS = ("skills", "agents", "catalog", "schemas", "evaluations")


class BuildPyWithCatalog(build_py):
    def run(self):
        super().run()
        package_data = Path(self.build_lib) / "sfaa" / "data"
        package_data.mkdir(parents=True, exist_ok=True)
        for name in BUNDLED_DIRS:
            source = ROOT / name
            if source.is_dir():
                destination = package_data / name
                if destination.exists():
                    shutil.rmtree(destination)
                shutil.copytree(source, destination, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for name in ("LICENSE", "LICENSE-CONTENT"):
            source = ROOT / name
            if source.is_file():
                shutil.copy2(source, package_data / name)
        self._catalog_outputs = [str(path) for path in package_data.rglob("*") if path.is_file()]

    def get_outputs(self, include_bytecode=1):
        return list(super().get_outputs(include_bytecode)) + getattr(self, "_catalog_outputs", [])


setup(cmdclass={"build_py": BuildPyWithCatalog})
