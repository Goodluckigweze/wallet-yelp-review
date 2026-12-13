import os

LINE = (
    "5 stars, up from 2: June's $61 karaoke mic bought at 2:04am and "
    "$11.99/mo astrology app unopened since May nearly exposed her, but "
    "her round-ups are my hush money; bless her, I'd hide anything."
)

assert len(LINE) <= 199
assert len(LINE.encode("ascii")) <= 199
assert LINE.isascii()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(LINE + "\n")

print(LINE)
