"""3D6 ABYSSIS — implementazione di riferimento del motore di gioco (LB1)."""
from . import dice, resolution, pillars  # noqa: F401
from .resolution import Outcome, CheckResult, resolve, compare, combine  # noqa: F401
from .pillars import Pillars  # noqa: F401

__version__ = "0.1.0"
RULES_VERSION = "LB1 (16/10/2026)"
