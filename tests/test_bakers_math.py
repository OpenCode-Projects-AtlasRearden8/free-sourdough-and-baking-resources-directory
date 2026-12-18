"""Offline automated tests for bakers_math.py.

Run with:  pytest
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bakers_math import (
    compute_recipe,
    ingredient_weight,
    hydration_water,
    percentage_of_flour,
    round1,
    salt_weight,
    starter_weight,
    total_dough_weight,
    yeast_weight,
)


def test_hydration_water():
    # 1000 g flour at 72% hydration -> 720 g water
    assert round1(hydration_water(1000, 72)) == 720.0


def test_salt_weight():
    # 500 g flour at 2% salt -> 10 g salt
    assert round1(salt_weight(500, 2)) == 10.0


def test_yeast_weight():
    # 600 g flour at 1% yeast -> 6 g yeast
    assert round1(yeast_weight(600, 1)) == 6.0


def test_starter_weight():
    # 800 g flour at 20% starter -> 160 g starter
    assert round1(starter_weight(800, 20)) == 160.0


def test_ingredient_weight_generic():
    # 1000 g flour at 0.5% -> 5 g
    assert round1(ingredient_weight(1000, 0.5)) == 5.0


def test_total_dough_weight():
    # sum of several weights
    assert total_dough_weight(1000, 720, 20, 10, 200) == 1950.0


def test_percentage_of_flour():
    # 200 g starter is 20% of 1000 g flour
    assert round1(percentage_of_flour(200, 1000)) == 20.0


def test_compute_recipe_full():
    # Standard formula: 1000 g flour, 72% hydration, 2% salt, 1% yeast, 20% starter
    recipe = compute_recipe(1000, 72, 2, 1, 20)
    assert round1(recipe["flour"]) == 1000.0
    assert round1(recipe["water"]) == 720.0
    assert round1(recipe["salt"]) == 20.0
    assert round1(recipe["yeast"]) == 10.0
    assert round1(recipe["starter"]) == 200.0
    assert round1(recipe["total"]) == 1950.0


def test_compute_recipe_with_add_ins():
    recipe = compute_recipe(500, 70, 2, 1, 0, olive_oil_pct=5, sugar_pct=3)
    assert round1(recipe["flour"]) == 500.0
    assert round1(recipe["water"]) == 350.0
    assert round1(recipe["salt"]) == 10.0
    assert round1(recipe["yeast"]) == 5.0
    assert round1(recipe["starter"]) == 0.0
    assert round1(recipe["olive_oil"]) == 25.0
    assert round1(recipe["sugar"]) == 15.0
    assert round1(recipe["total"]) == 905.0


def test_scale_up_recipe():
    # Same percentages scaled from 1000 g to 1500 g flour
    small = compute_recipe(1000, 72, 2, 1, 20)
    large = compute_recipe(1500, 72, 2, 1, 20)
    assert round1(large["water"]) == round1(small["water"]) * 1.5
    assert round1(large["total"]) == round1(small["total"]) * 1.5


def test_scale_down_recipe():
    small = compute_recipe(1000, 72, 2, 1, 20)
    half = compute_recipe(500, 72, 2, 1, 20)
    assert round1(half["water"]) == round1(small["water"]) * 0.5
    assert round1(half["total"]) == round1(small["total"]) * 0.5


def test_round1():
    assert round1(1.25) == 1.2 or round1(1.25) == 1.3  # banker's rounding edge
    assert round1(1.249) == 1.2
    assert round1(1.251) == 1.3


def test_zero_flour_percentage_raises():
    try:
        percentage_of_flour(10, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for zero flour weight")
