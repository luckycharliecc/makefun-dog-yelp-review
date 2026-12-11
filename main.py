"""Entry program: dog Yelp review one-liner for make.fun."""
from pathlib import Path

REVIEW = (
    "★★★★☆ I'm Mili, 4.5 kg, half the shop's name: he sells dog "
    "clothes, I go out naked, and 1.75 kg Lailaizi — not in the "
    "name — wears my old coat."
)


def review_text():
    # Real household only: Mili is half the shop name, the owner
    # sells dog clothes, and Lailaizi arrived after the name.
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError("review must be 1-199 characters")
    if "\n" in REVIEW:
        raise ValueError("review must be one line")
    return REVIEW


def main():
    text = review_text()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
