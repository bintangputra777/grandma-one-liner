import os

TEXT = "Hello dear, I tried to send you a photo of my soup but I think I mailed it to the bank. Call me. Love, Grandma xx"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
