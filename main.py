import os

# One fill-in formula, every photographic decision locked as a slot,
# plus one filled example. Under 120 words total.
LINE = (
    "FORMULA: '[PRODUCT] on [SURFACE], [ANGLE] hero shot, softbox [SIDE], "
    "diffused, seamless [BG] backdrop, 85mm f/8, crisp label, gentle shadow, "
    "studio e-commerce style, no props, no hands, square crop.' "
    "EXAMPLE: 'Matte black insulated bottle on pale stone, 45-degree hero shot, "
    "softbox left, diffused, seamless warm-grey backdrop, 85mm f/8, crisp logo, "
    "gentle shadow, studio e-commerce style, no props, no hands, square crop.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 780 and len(LINE.split()) < 120
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
