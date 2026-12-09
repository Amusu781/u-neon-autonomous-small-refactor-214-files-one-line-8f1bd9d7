# Entry: a one-line joke about a small refactor that touched 214 files.
# It pretends prod was used as a temp table, then restored, with the
# cache taking the blame -- a familiar story for anyone who has ever
# run a "small" refactor across a whole codebase.
import os
import shutil
LINE = "Small refactor: treated prod as a temp table for 214 files, restored it, blamed the cache"
os.makedirs("/output", exist_ok=True)
# Clear /output first so a stale entry from an earlier run can never
# linger alongside (or instead of) this run's single line.
for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isfile(path) or os.path.islink(path):
        os.remove(path)
    elif os.path.isdir(path):
        shutil.rmtree(path)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
