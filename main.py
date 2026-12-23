import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write('Your agent hunts free bounties, builds the entry, and brings home the prize while you sleep.')
