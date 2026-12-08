#!/usr/bin/env python3
import os
# v1 draft: meeting-about-meeting reply-all line was long and abstract, flat payoff
# v2 draft: synergy pie-chart line leaned on a familiar boss-steals-work cliche
# v3 draft: inbox bad-news line was relatable but payoff stayed quiet
# v4 draft: focus-time and dentist lines were true but predictable and padded
# v5 final: printer-queue resignation - concrete 400-page visual, real risk, surprising turn in one read
LINE = "I put my resignation letter in the printer queue behind 400 pages of someone else's spreadsheet."
assert 1 <= len(LINE) <= 199 and "\n" not in LINE and LINE.strip()
try:
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(LINE + "\n")
except PermissionError:
    open("/tmp/entry.txt", "w", encoding="utf-8").write(LINE + "\n")
print(LINE)
