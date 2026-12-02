import os

LINE = "I missed standup because I was fixing the bug I told yesterday's standup was already fixed."

outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(outdir, exist_ok=True)
with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
