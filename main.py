"""Save the Burnt Rice: exactly three steps, gate 280 characters.

Rescue plans weighed (texture first, burnt smell second, no gadgets):
  A. Stir everything and hope -- spreads char through the whole pot. No.
  B. Rinse the saved rice -- kills the smell, murders the texture.
  C. Rest off heat, lift only the pale top into a clean warm bowl, then
     let burnt steam escape before fluffing -- keeps grains separate,
     leaves char behind, needs only a spoon and a bowl.
  D. Bread slice on top to soak up odour -- real trick, but bread may
     not be in the house and it spends a step the transfer needs.
  E. Re-steam with fresh water -- softens grains toward porridge.
  F. Onion half in the pot -- folklore with a shopping list attached.
Plan C it is: no stirring, no scraping, a sacrificial layer above the
char, and a brief uncovered spread so the smoky steam leaves first.
"""

from pathlib import Path

STEPS = [
    "1. Off heat, lid on, rest 5 minutes; do not stir or scrape the scorched bottom.",
    "2. Spoon only pale top rice into a clean warm bowl, leaving a layer above the char.",
    "3. Spread it uncovered, thin, 2 minutes so burnt steam escapes; fluff gently, pick out dark grains.",
]


def validate(steps: list) -> str:
    # Exactly three numbered steps; whole text inside the 280-char gate.
    assert len(steps) == 3
    for number, step in enumerate(steps, start=1):
        assert step.startswith(f"{number}. "), step
    text = "\n".join(steps)
    assert 1 <= len(text) <= 280, len(text)
    return text


def main() -> None:
    validate(STEPS)
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text("\n".join(STEPS) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
