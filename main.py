#!/usr/bin/env python3
"""One-line cheeseburger recipe, rewritten by hand on 2026-12-24.

The recipe text goes to entry.txt under
$MAKEFUN_OUTPUT_DIR, or /output when that is unset, once
it clears the character gate.
"""
import os
import sys

RECIPE = (
    "Toast a soft bun, sear a thin salted beef patty hard, melt "
    "American cheese on it, add ketchup, mustard, minced onion and "
    "two pickles, wrap 1 minute."
)
MAX_CHARS = 160


def validate(recipe):
    if not recipe.strip():
        return "recipe is empty"
    if len(recipe) > MAX_CHARS:
        return f"recipe is {len(recipe)} chars, max {MAX_CHARS}"
    return None


def write_recipe(recipe):
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    data = (recipe + "\n").encode("utf-8")
    with open(target, "wb") as out:
        out.write(data)
    os.chmod(target, 0o644)
    with open(target, "rb") as out:
        if out.read() != data:
            return "recipe readback mismatch"
    print(f"recipe entry written ({len(recipe)} characters)")
    return None


def main():
    issue = validate(RECIPE) or write_recipe(RECIPE)
    if issue:
        print(issue, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
