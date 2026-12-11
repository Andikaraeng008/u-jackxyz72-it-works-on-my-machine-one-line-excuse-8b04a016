import os

# One line, at most 200 characters, per the official gate.

TEXT = "It works on my machine because my laptop still has the undocumented .env from March, three cached logins, and a database named final_FINAL2 that production has never met."

assert 1 <= len(TEXT) <= 200
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
