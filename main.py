import os

LINE = "I remembered in March, hid your gift so well I accused Priya of stealing it, then found it yesterday in my freezer beside your cake — Priya now charges me $20 to remind me of my own name."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE))
