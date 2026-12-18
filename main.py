#!/usr/bin/env python3
"""The Funniest Three-Word Production Incident (u-kilnforge-auto-the-funniest-three-word-production-793ef318).

The entry text is fixed: no network, no randomness, every run writes the
same bytes so both graded runs match exactly.
"""
import pathlib

LINE = (
'''
Deploy. Broke. Rollback.
'''
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
