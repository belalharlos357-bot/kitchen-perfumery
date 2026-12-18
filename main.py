import os

MAX_CHARS = 1000

ENTRY = "Black Opium-Inspired Coffee Vanilla (30g): Coffee CO2 1.5g, Vanilla Absolute 1.3g, Jasmine Absolute 0.6g, Orange Blossom Absolute 0.5g, Pear Accord 0.6g, Pink Pepper EO 0.4g, Patchouli EO 0.3g, Cedarwood EO 0.4g, Perfumer’s Alcohol 95% 24.4g. Total 30.0g (~19% concentrate). Tare scale. Add fragrance materials first, weighing each addition. Add alcohol last. Cap, shake 1 min. Label with date. Macerate 3 weeks cool, dark, shaking every few days. Rest 2 days. Transfer to spray bottle. Patch test: dab on inner elbow, wait 24 hours, wash off; do not use if redness or itching occurs. Flammable. Avoid eyes, broken skin, children. Notes: Coffee, Vanilla (lead); Jasmine, Orange Blossom (heart); Pear, Pink Pepper (top); Patchouli, Cedar (base)."


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS and ENTRY.strip()
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
