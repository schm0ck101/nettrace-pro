"""Chaque module du paquet doit s'importer : PyInstaller écarte sans erreur un
module qui ne compile pas, et l'exe plante alors au démarrage."""
import importlib
import pkgutil

import pytest

import nettrace

MODULES = sorted(m.name for m in pkgutil.walk_packages(nettrace.__path__, "nettrace."))


@pytest.mark.parametrize("name", MODULES)
def test_module_importe(name):
    importlib.import_module(name)
