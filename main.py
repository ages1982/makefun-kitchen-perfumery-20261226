"""Write the entry text."""
import os

TEXT = "Dark gourmand, ~20g: perfumer's alcohol 15.0g, vanilla absolute 1.4g, black coffee absolute 1.0g, cedarwood 0.6g, jasmine absolute 0.5g, patchouli 0.45g, orange blossom absolute 0.4g, pear accord 0.3g, pink pepper 0.15g. Weigh into glass; stir coffee into vanilla until dark and bitter-sweet, add patchouli and cedar, then jasmine and orange blossom, finally pear and pink pepper; top with alcohol, cap, shake 30s. Macerate dark and cool 14 days, shaking daily; rest 48h, chill 2h, filter if cloudy, cure 7 more days. Patch-test one drop inside the elbow, wait 24h; skip if red or itchy, dilute with alcohol if strong. Flammable; keep from eyes and flame."
assert 1 <= len(TEXT) <= 1000

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
