from pathlib import Path

TEXT = """Halte Soup & Bread — tomato and lentil soup, sourdough rolls, by the bus stop.
Day 1 · COLD
Nora: I drove the night bus for thirty years. I write prices in this little blue book. How much is tomato soup, when do you close, and could you keep me a roll tomorrow? I like facing the stop, so I never miss my bus.
Shop: Tomato soup is $4, we close at 7 p.m., and yes — tomorrow I'll keep one sourdough roll for you until 6 p.m.; it's $2.
Day 2 · DARK
Nora: My book says two free rolls kept until seven — is that right?
Shop: Nearly. I promised one roll, kept until 6 p.m., for $2 — here it is. I've left the seat facing the stop empty for you.
Day 3 · KETTLE
Nora: Since I'm a regular now, may I have free soup every day?
Shop: I can't do that, Nora; the soup must pay for itself. But after 5 p.m. a small cup of leftover soup is $2, if any is left.
"""


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
