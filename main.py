import os

TEXT = (
    "La Vie Est Belle-inspired kitchen perfume, 30.0g batch. "
    "Use cosmetic-grade fragrance oils for each note. "
    "Top: blackcurrant 0.8g, pear 1.0g. "
    "Heart: iris 0.7g, jasmine 0.9g, orange blossom 0.8g. "
    "Base: praline 1.1g, vanilla 0.9g, patchouli 0.4g, tonka bean 0.4g. "
    "Perfumer alcohol 23.0g. Total: 30.0g: fruity opening, floral heart, "
    "sweet praline-vanilla drydown. "
    "1) Tare a clean amber bottle on a 0.1g scale. Add alcohol, then base, "
    "heart and top oils in that order, taring between each. "
    "2) Cap and swirl 30 seconds until clear. "
    "3) Macerate 14 days in a dark cupboard, shaking gently once a day "
    "for the first week. "
    "4) Rest 2 more days, then decant into a spray bottle. "
    "Patch-test first: dab a little inside your elbow, wait 24 hours, "
    "and do not wear it if irritation appears."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
