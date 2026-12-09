import os

# Entry for make.fun: Best Excuse Wins.
# Writes exactly one line — the entry — to /output/entry.txt.
# The server moved the deadline to last Tuesday; the deploy is still 'almost ready'.
LINE = "The deadline moved because the server did — to a timezone where it is still last Tuesday and the deploy is still 'almost ready'."
# 128 characters — inside the 140-character gate.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
