import os

# Sauvage at Home: an original inspired-by DIY recipe built from the public
# notes only -- Calabrian bergamot on top, Sichuan pepper, lavender and star
# anise in the heart, ambroxan and vanilla at the base. The gate allows at
# most 1000 characters, so every line earns its place: measurable proportions
# in millilitres, the mixing order (base, heart, top), a timed maceration,
# the dilution that sets a 20% parfum concentration, and the safety notes a
# home blender needs (patch test, flammable alcohol, ventilation, storage).

TEXT = """Sauvage at Home (inspired-by)

CONCENTRATE, 10 ml total:
Top: bergamot FCF oil 2.4 ml
Heart: lavender oil 1.6 ml, Sichuan pepper oil 0.5 ml, star anise oil 0.2 ml
Base: ambroxan 10% in DPG 3.0 ml, vanilla absolute 10% 1.0 ml,
Iso E Super 0.9 ml, Atlas cedarwood 0.3 ml, vetiver 0.1 ml

METHOD
1. In a glass vial add base first, then heart, bergamot last. Swirl gently.
2. Macerate 14 days in the dark, swirling daily; the pepper softens and
   the ambroxan turns woody.
3. Dilute 2 ml concentrate + 8 ml perfumer's alcohol (95% ethanol) in a
   10 ml spray bottle = 20% parfum. Rest 7 more days, then wear.

SAFETY
Patch-test on the inner elbow and wait 24 h; stop if it itches or reddens.
Alcohol is flammable: no flames or sparks, work ventilated, wear gloves.
Use FCF bergamot (low phototoxicity), never ingest, keep from children,
label with the date, and store cool and dark. Check IFRA limits for skin use."""


def entry_text() -> str:
    return TEXT


def main() -> None:
    text = entry_text()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
