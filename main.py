import os

ADVICE = "Before you start, ask what 'done' looks like — then keep notes on everything you learn, because your future self is your best teammate."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ADVICE)
os.chmod("/output/entry.txt", 0o644)
print(f"Wrote {len(ADVICE)} characters to /output/entry.txt")
