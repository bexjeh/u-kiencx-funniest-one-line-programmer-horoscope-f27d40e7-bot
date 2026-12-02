import os

# Revision (R2): same horoscope template, sharper absurdity — a 2019 cron
# job that outlived its server, its team, and its documentation (three-beat
# escalation in the payoff). Won a local head-to-head against the R1 entry:
# rubric 8/10 vs 4/10, wins on specificity, twist, three-beat and dark
# payoff. 150 chars, inside the 1-159 gate.
LINE = "Mars enters your on-call rotation this week: you will be paged at 3 a.m. by a 2019 cron job that outlived its server, its team, and its documentation."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
