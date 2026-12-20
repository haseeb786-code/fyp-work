# Abdul Haseeb · FYP 36 · 20 December 2026

[Download the presentation](FYP36_Abdul_Haseeb_Defense.pptx) · [Python source](FYP36_Build.py) · [Source backlog](../../00_Current_Baseline/Review_Package/03_Product_Backlog/FYP36_Product_Backlog.md)

The 12 slides cover the whole project. Open the Notes pane for the speaking script, sources and transition cues. The presentation uses synthetic C01 records. Screens illustrate a proposal, performance figures are targets and the subscription scenarios are hypothetical. Desktop PowerPoint playback needs a rehearsal.

## Rebuild from the repository root

Use Python 3.10 or newer with Arial or Liberation Sans available. Supply the version 0.1 Markdown backlog to verify the counts for this deck. The script checks its snapshot before saving. Write the rebuilt file outside the source presentation folder.

```bash
python -m pip install python-pptx matplotlib numpy Pillow lxml
python 03_Presentations_and_Defense/2026-12-20_Abdul_Haseeb/FYP36_Build.py --backlog 00_Current_Baseline/Review_Package/03_Product_Backlog/FYP36_Product_Backlog.md --out FYP36_Rebuilt.pptx
```

The script uses a fixed snapshot if the backlog argument is omitted. When requirements change, revise the narrative, charts and assertions together.
