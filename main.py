from pathlib import Path

TEXT = (
    "Madam Moiselle-inspired DIY (10ml jojoba). Drops: Top 6 orange,4 mandarin,3 bergamot,2 orange blossom; "
    "Heart 5 Turkish rose,4 jasmine,2 ylang-ylang,2 mimosa; Base 3 patchouli,3 white musk,2 vanilla,1 vetiver,1 tonka,1 opoponax. "
    "Cap 4wk dark,shake daily. Patch-test 24h;avoid eyes."
)

def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
