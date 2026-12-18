import os

TEXT = """Kitchen Perfumery: Inspired-By Black Opium (10 g concentrate)
Home interpretation of public notes: black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar. Not affiliated.

Weigh (skin-safe aroma oils, grams):
Vanilla 2.4 | Black coffee 1.8 | Jasmine 1.5 | Orange blossom 1.2
Pear 1.0 | Cedarwood 0.8 | Patchouli 0.7 | Pink pepper 0.6

Method:
1. Clean glass vial: add base vanilla, patchouli, cedarwood. Stir.
2. Add heart jasmine, orange blossom, pear. Stir gently.
3. Add coffee and pink pepper last. Cap, shake 30 seconds.
4. Rest 7 days dark/cool, shaking daily.
5. Dilute: 2 g blend + 8 g perfumer's alcohol = ~20% EDP. Roll-on: 1 g + 9 g fractionated coconut oil.
6. Macerate 14-28 days dark; coffee/vanilla smooth out, flowers stay bright. Label date.

Safety: patch-test inner elbow 24 h; stop if red/itchy. Avoid eyes, broken skin, children, flame. Obey supplier IFRA limits. Tune: +pear/pink pepper = sparkle, +vanilla = sweetness."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
