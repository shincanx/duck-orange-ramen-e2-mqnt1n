"""Duck, Orange Peel, Skin Crumbs — one-line ramen, entry two.

Design notes for this bowl, because a single line has to carry the whole
recipe and every clause earns its place:

The duck is the engine. Two breasts seared skin-down do three jobs at
once: the skin renders into a deep amber shell, the fat that pools in the
pan becomes the aromatic base of the broth, and the crisped trimmings
come back at the end as crumbs. Nothing is wasted and nothing extra is
bought — the bowl seasons itself from one ingredient.

Orange peel is the twist that keeps duck fat from sitting heavy. Citrus
oil against rich poultry fat is an old pairing (duck a l'orange), but in
a ramen broth it reads brighter and cleaner: a ten-minute simmer pulls
the perfume out of the peel without the bitterness a longer boil would
drag in, and ginger plus mirin round the edges so the soy stays savoury
rather than sharp.

Timing is written the way a cook actually moves. Seven minutes skin-down
is long enough to render without scorching; ninety seconds keeps fresh
noodles springy once hot broth hits them; a six-and-a-half-minute egg
gives a jammy yolk that sauces the bowl as it breaks. The scallion is
charred, not raw, so its sweetness echoes the caramelised skin.

The last instruction matters most: skin crumbs go on last, after the
broth, so the crunch survives to the final bite instead of going soggy
in the soup. One line, one pan of duck, one pot of broth — cookable
exactly as written, with the memorable trick saved for the end.
"""

import os

# Final line, tightened to the gate: quantities in, filler out, and the
# skin-crumb trick kept as the closing beat so it lands last.
LINE = (
    "Sear 2 duck breasts skin-down 7min, rest, slice; simmer fat+500ml "
    "stock+3tbsp soy+mirin+ginger+orange peel 10min; boil 120g noodles "
    "90s; top duck, charred scallion, 6½min egg, skin crumbs last."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
