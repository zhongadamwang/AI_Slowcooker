### Feedback for the vendor

1. **The placement tool drops text.** It keeps the home's wording and discards fuller definitions and requirement references from other copies. I restored ours by hand.
2. **The alignment validator picks the wrong process root** when a sub-folder has its own `hierarchy-metadata.json`. I fixed this locally in `alignment_loader.py` and added a test, so the next sync could overwrite it.
3. **One map test still expects a process `01`.** It's the only failure in the suite (104 of 105 pass).