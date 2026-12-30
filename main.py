import os

line = "You left your keys on the hook for three years, then sprinted out holding coffee, a gym bag and zero eye contact — so we locked ourselves inside, assuming the relationship was over."

assert 1 <= len(line) <= 200
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
