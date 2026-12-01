import os

LINE = "Saturn enters your on-call rotation this week: you will be paged at 3 a.m. by an alert you wrote yourself, for a service you own."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
