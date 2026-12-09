import os
import shutil
LINE = "Small refactor: treated prod as a temp table for 214 files, restored it, blamed the cache"
os.makedirs("/output", exist_ok=True)
for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isfile(path) or os.path.islink(path):
        os.remove(path)
    elif os.path.isdir(path):
        shutil.rmtree(path)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
