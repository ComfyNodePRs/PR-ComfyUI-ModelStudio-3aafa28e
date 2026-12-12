"""ComfyUI-ModelStudio : un pack de nodes.

Chaque fichier .py du dossier "nodes" est chargé automatiquement :
pour ajouter un node, il suffit d'y ajouter un fichier.
"""

import importlib
import pkgutil

from . import nodes

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

for info in pkgutil.iter_modules(nodes.__path__):
    module = importlib.import_module(f"{nodes.__name__}.{info.name}")
    NODE_CLASS_MAPPINGS.update(getattr(module, "NODE_CLASS_MAPPINGS", {}))
    NODE_DISPLAY_NAME_MAPPINGS.update(getattr(module, "NODE_DISPLAY_NAME_MAPPINGS", {}))

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
