import os

PARTS = [
    "★☆☆☆☆ Carried me everywhere, ",
    "then emptied me at 2 a.m. on a 'limited' hoodie; ",
    "the gym app he hasn't opened since spring ",
    "still bills us monthly. ",
    "Would not be his wallet again.",
]

text = "".join(PARTS)
try:
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
except OSError:
    out = "entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(text)
