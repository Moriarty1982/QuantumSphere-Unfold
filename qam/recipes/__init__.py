"""Exact research recipes for MMA ``READOUT`` (rounds v4.10.0-r75 and later).

Each recipe module defines ``RECIPES``, a mapping from the recipe name used in
``arguments.recipe`` to a function ``evaluate(arguments) -> dict``.  The
function returns a dict with

* ``result``: the structured, JSON-serialisable readout;
* ``obligations``: open conditions (validity conditions, guards); a non-empty
  list turns the MMA status into ``guard``;
* ``set_premises``: premises the recipe takes as given (postulates, settings),
  so that the receipt never presents them as derived;

and raises ``ValueError`` for a malformed request (MMA status ``reject``).

The adapter in ``qam.tools.readout_db`` records the SHA-512 of the recipe
module in the receipt.  Passing a recipe never closes OP1-OP5, C5 or C6/T2.
"""

import importlib

MODULES = ("prediction_register", "z3_copies", "hs_tower", "h227_masses", "mml2_z6_branch", "mml2_z3_recipes",
           "mml2_hs_tower", "htest")


def registry():
    """Map recipe names to (module, function) for the modules present."""
    table = {}
    for name in MODULES:
        try:
            module = importlib.import_module(f"{__name__}.{name}")
        except ModuleNotFoundError as error:
            if error.name == f"{__name__}.{name}":
                continue
            raise
        for recipe, function in module.RECIPES.items():
            if recipe in table:
                raise RuntimeError(f"Recipe {recipe} is declared twice")
            table[recipe] = (module, function)
    return table


def outcome(result, obligations=(), set_premises=()):
    """Build the return value of a recipe function."""
    return {"result": result, "obligations": list(obligations), "set_premises": list(set_premises)}
