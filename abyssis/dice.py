"""Dadi 3D6 e Dadi Estesi (LB1, Cap. I.2.1-I.2.2, I.7).

Tutto il modulo e' deterministico: il generatore casuale e' iniettabile
(qualunque oggetto con ``randint(a, b)``), cosi' un videogioco puo' usare il
proprio RNG con seed, registrare i tiri o rigiocarli (replay/netcode).
"""
from __future__ import annotations

import itertools
import random
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from typing import Dict, Optional, Protocol, Tuple

AUTO_SUCCESS = "AUTO_SUCCESS"
AUTO_FAILURE = "AUTO_FAILURE"


class RNG(Protocol):
    def randint(self, a: int, b: int) -> int: ...


def clamp_degree(net_degree: int) -> int:
    """Grado netto G gia' compensato (I.2.2). Valori oltre +-3 restano tali:
    la griglia li tratta come automatici (>= +4 / <= -4)."""
    return int(net_degree)


def dice_config(net_degree: int) -> Optional[Tuple[int, str]]:
    """Griglia dei gradi netti (I.2.2).

    Restituisce (numero_dadi, 'low'|'high'|'all') oppure None per gli
    esiti automatici (G >= +4 Successo Automatico, G <= -4 Fallimento Automatico).
    Vantaggio (G>0) conserva i tre PIU' BASSI; Svantaggio i tre PIU' ALTI.
    """
    g = clamp_degree(net_degree)
    if g >= 4 or g <= -4:
        return None
    if g == 0:
        return (3, "all")
    return (3 + abs(g), "low" if g > 0 else "high")


def automatic_outcome(net_degree: int) -> Optional[str]:
    if net_degree >= 4:
        return AUTO_SUCCESS
    if net_degree <= -4:
        return AUTO_FAILURE
    return None


@dataclass(frozen=True)
class Roll:
    """Lancio effettivo: tutti i dadi, i tre conservati e R (Risultato Definitivo)."""

    all_dice: Tuple[int, ...]
    kept: Tuple[int, ...]
    net_degree: int

    @property
    def R(self) -> int:  # noqa: N802 (nome del manuale)
        return sum(self.kept)


def keep_three(dice: Tuple[int, ...], mode: str) -> Tuple[int, ...]:
    s = sorted(dice)
    if mode == "all":
        return tuple(s)
    if mode == "low":
        return tuple(s[:3])
    if mode == "high":
        return tuple(s[-3:])
    raise ValueError(mode)


def roll(net_degree: int, rng: Optional[RNG] = None) -> Optional[Roll]:
    """Lancia secondo la griglia; None se l'esito e' automatico (nessun dado)."""
    cfg = dice_config(net_degree)
    if cfg is None:
        return None
    rng = rng or random
    n, mode = cfg
    dice = tuple(rng.randint(1, 6) for _ in range(n))
    return Roll(dice, keep_three(dice, mode), net_degree)


@lru_cache(maxsize=None)
def sum_distribution(net_degree: int) -> Dict[int, Fraction]:
    """Distribuzione ESATTA di R (somma dei tre dadi conservati) per G in -3..+3.

    Enumerazione completa delle 6^n combinazioni equiprobabili (n <= 6,
    46.656 casi): nessuna approssimazione.
    """
    cfg = dice_config(net_degree)
    if cfg is None:
        raise ValueError("Esito automatico: nessuna distribuzione di dadi (I.2.3)")
    n, mode = cfg
    counts: Dict[int, int] = {}
    for dice in itertools.product(range(1, 7), repeat=n):
        r = sum(keep_three(dice, mode))
        counts[r] = counts.get(r, 0) + 1
    total = 6 ** n
    return {r: Fraction(c, total) for r, c in sorted(counts.items())}


def combinations_3d6() -> Dict[int, int]:
    """Frequenze su 216 delle somme 3..18 (tabella I.7.1)."""
    return {r: int(p * 216) for r, p in sum_distribution(0).items()}
