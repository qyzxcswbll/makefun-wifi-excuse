import os

line = "Sorry I dropped you mid-call — your neighbour microwaved a burrito and, for three minutes, it had a stronger personality than my signal."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
