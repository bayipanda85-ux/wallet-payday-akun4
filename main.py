"""Your wallet, the day after payday: one honest line.

The comedy is in the audit trail. A generic "I'm broke" says nothing;
a wallet that can itemise its own emptying -- rent paid, motorbike
instalment gone, one office-wide meatball treat, and an online shop
that won three separate rounds of "just this once" -- is telling a
story every salaried person recognises from their own pocket.
"""

import os

# The line is written in Indonesian because the details are: kos
# (boarding-house rent), a motorbike instalment, bakso for the whole
# office, and Shopee. Translating it would sand off exactly the
# specificity the brief rewards.
LINE = (
    "Kemarin Rp5,2 juta, hari ini Rp43 ribu dan struk Indomaret: kos lunas, "
    "cicilan motor jalan, bakso se-kantor ditraktir, Shopee menang tiga kali."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Enforce the gate: one line, non-blank, at most 200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def ledger() -> list[tuple[str, str]]:
    """Where the money went, in the order the wallet felt it.

    Payday confidence spends in a fixed sequence: obligations first
    (kos, instalment), generosity second (the office bakso), and
    only then the three small surrenders that each called themselves
    the last one. The Rp43 ribu left over is not savings; it is the
    receipt money, enough for parking and one more Indomaret stop.
    """
    return [
        ("kos", "lunas, sebulan aman"),
        ("cicilan motor", "jalan, tidak menunggak"),
        ("bakso se-kantor", "ditraktir, reputasi naik"),
        ("Shopee x3", "menang tiga kali atas nama 'sekali ini aja'"),
        ("sisa", "Rp43 ribu dan struk Indomaret"),
    ]


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, readable by the grader."""
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def verdict(remaining_rupiah: int = 43_000) -> str:
    """The wallet's own ruling on the day after.

    Under fifty thousand rupiah the wallet stops being a store of
    value and becomes evidence: every remaining note is already
    spoken for by parking, fuel, or one last convenience-store stop
    it will pretend was essential.
    """
    if remaining_rupiah >= 500_000:
        return "masih bisa traktir, hati-hati"
    if remaining_rupiah >= 50_000:
        return "mode hemat sampai gajian berikutnya"
    return "bukan dompet lagi, ini bukti kejadian"


def main() -> None:
    line = validate(LINE)
    path = write_entry(line)
    print(f"{line} ({len(line)} chars) -> {path}")
    for item, note in ledger():
        print(f"  {item}: {note}")
    print("vonis dompet:", verdict())


if __name__ == "__main__":
    main()
