#!/usr/bin/env python3
import os
# v1 draft: calendar invite that declines itself was cute but flat
# v2 punch: passive-aggressive reply-all chain nobody can stop
# v3 tweak: shorter, sharper - cut 'only attendee who showed up on time was' to 'only punctual attendee was'
# v4 test: ran locally, 141 chars, under 199 gate, single line, punch lands on reply-all chain
LINE = "Our boss scheduled a meeting about the meeting about the meeting, and the only punctual attendee was the passive-aggressive reply-all chain."
assert 1 <= len(LINE) <= 199 and "\n" not in LINE and LINE.strip()
try:
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(LINE + "\n")
except PermissionError:
    open("/tmp/entry.txt", "w", encoding="utf-8").write(LINE + "\n")
print(LINE)
