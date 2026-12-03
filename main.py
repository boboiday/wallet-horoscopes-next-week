import os

LINE = "Next week, your dust becomes a fortune: minus gas, minus fees, minus the fortune."

if not 1 <= len(LINE) <= 140 or len(LINE.split()) > 20:
    raise SystemExit("entry fails the gate")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
