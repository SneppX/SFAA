"""Setuptools build hook that bundles the canonical repository catalog."""

from pathlib import Path
import shutil

from setuptools import setup
from setuptools.command.build_py import build_py as _build_py

ROOT = Path(__file__).parent.resolve()
BUNDLED_DIRS = ("skills", "agents", "catalog", "schemas", "evaluations")


class build_py(_build_py):
    def run(self):
        super().run()
        destination = Path(self.build_lib) / "sfaa" / "data"
        destination.mkdir(parents=True, exist_ok=True)
        for name in BUNDLED_DIRS:
            source = ROOT / name
            target = destination / name
            if source.is_dir():
                shutil.copytree(
                    source,
                    target,
                    dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
                )
        for name in ("LICENSE", "LICENSE-CONTENT"):
            source = ROOT / name
            if source.is_file():
                shutil.copy2(source, destination / name)

    def get_outputs(self, include_bytecode=1):
        outputs = list(super().get_outputs(include_bytecode))
        destination = Path(self.build_lib) / "sfaa" / "data"
        if destination.is_dir():
            outputs.extend(str(path) for path in destination.rglob("*") if path.is_file())
        return outputs


setup(cmdclass={"build_py": build_py})
