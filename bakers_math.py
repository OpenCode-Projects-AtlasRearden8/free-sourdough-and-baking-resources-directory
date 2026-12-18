"""Baker's percentage math functions used by the sourdough calculator tools.

All functions work purely offline with no external dependencies.
Mirrored in the HTML calculator (`html/calculator.html`) as vanilla JavaScript.
"""

from __future__ import annotations

from typing import Optional


def ingredient_weight(flour_weight: float, percentage: float) -> float:
    """Return ingredient weight given flour weight and baker's percentage."""
    return flour_weight * percentage / 100.0


def hydration_water(flour_weight: float, hydration_pct: float) -> float:
    """Return water weight given flour weight and hydration percentage."""
    return ingredient_weight(flour_weight, hydration_pct)


def salt_weight(flour_weight: float, salt_pct: float) -> float:
    """Return salt weight given flour weight and salt percentage."""
    return ingredient_weight(flour_weight, salt_pct)


def yeast_weight(flour_weight: float, yeast_pct: float) -> float:
    """Return yeast weight given flour weight and yeast percentage."""
    return ingredient_weight(flour_weight, yeast_pct)


def starter_weight(flour_weight: float, starter_pct: float) -> float:
    """Return starter weight given flour weight and starter percentage."""
    return ingredient_weight(flour_weight, starter_pct)


def total_dough_weight(*weights: float) -> float:
    """Return the sum of all ingredient weights."""
    return sum(weights)


def percentage_of_flour(ingredient_weight: float, flour_weight: float) -> float:
    """Return ingredient as a percentage of total flour weight."""
    if flour_weight == 0:
        raise ValueError("flour_weight must be non-zero")
    return ingredient_weight / flour_weight * 100.0


def round1(value: float) -> float:
    """Round to one decimal place."""
    return round(value, 1)


def compute_recipe(
    flour_weight: float,
    hydration_pct: float,
    salt_pct: float,
    yeast_pct: float,
    starter_pct: float,
    olive_oil_pct: float = 0.0,
    sugar_pct: float = 0.0,
) -> dict[str, float]:
    """Compute all ingredient weights from flour weight and percentages."""
    water = hydration_water(flour_weight, hydration_pct)
    salt_w = salt_weight(flour_weight, salt_pct)
    yeast_w = yeast_weight(flour_weight, yeast_pct)
    starter_w = starter_weight(flour_weight, starter_pct)
    olive_oil_w = ingredient_weight(flour_weight, olive_oil_pct)
    sugar_w = ingredient_weight(flour_weight, sugar_pct)
    total = total_dough_weight(
        flour_weight, water, salt_w, yeast_w, starter_w, olive_oil_w, sugar_w
    )
    return {
        "flour": flour_weight,
        "water": water,
        "salt": salt_w,
        "yeast": yeast_w,
        "starter": starter_w,
        "olive_oil": olive_oil_w,
        "sugar": sugar_w,
        "total": total,
    }
