#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt (and stdout).
Deterministic, standard library only, no network, no randomness.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build {APP} - {ONE_LINE_GOAL} - "
    "for {USERS} with {STACK}.\n"
    "\n"
    "Non-negotiable rules:\n"
    "1. strict mode on; no `any`, no `as` casts, no `// @ts-ignore`, "
    "no eslint-disable. Every function fully typed; every error handled "
    "explicitly - typed errors or Result, never a silent catch.\n"
    "2. Small pure modules, one job each; no dead code, no TODOs.\n"
    "3. Tests for every public function plus edge cases; {TEST_CMD} "
    "must pass.\n"
    "4. {BUILD_CMD} and {LINT_CMD} must finish green with zero warnings "
    "before you call it done - fix the code, never weaken a check.\n"
    "Variants: {MODE=strict|pragmatic} - strict demands exhaustive tests; "
    "pragmatic allows one documented exception per module, never in types.\n"
    "\n"
    "Verify before shipping: run the {HAPPY_PATH} end to end, then show "
    "the passing test output, build log and lint log. Any failure means "
    "fix the code and re-run the whole gate.\n"
    "Deliver working code only, plus a 5-line summary: what changed and "
    "how it was verified."
)


def main() -> None:
    text = FORMULA
    if not (1 <= len(text.encode("utf-8")) <= 1000):
        raise SystemExit(
            f"entry must be 1-1000 UTF-8 chars, got "
            f"{len(text.encode('utf-8'))}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
