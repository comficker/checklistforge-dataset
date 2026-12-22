# ChecklistForge open checklist dataset

485 practical checklists (17,068 items) from [ChecklistForge](https://checklistforge.com), in JSON, JSONL and CSV. Home, cleaning, moving, travel, health, HR, workplace safety, inspections, vehicles, aviation and more. 83 of them, mostly safety, food, vehicle, construction and compliance checklists, list the official sources they were checked against (OSHA, FMCSA, FDA, EPA, CDC, IRS, FAA…) and the date they were last reviewed.

Every record links to its page, where the checklist can be ticked off online, edited, and downloaded as a printable or fillable PDF.

License: [CC BY 4.0](LICENSE). Use it for anything, including commercial work, as long as you credit ChecklistForge and link to the checklist (see Attribution).

## Files

| File | What it is |
|---|---|
| `data/checklists.json` | All checklists as one JSON array |
| `data/checklists.jsonl` | Same data, one checklist per line |
| `data/items.csv` | One row per item: slug, checklist, category, section, item, note, url |

## Record format

```json
{
  "slug": "ladder-inspection-checklist",
  "name": "Ladder Inspection Checklist",
  "url": "https://checklistforge.com/checklist/ladder-inspection-checklist",
  "category": "Workplace Safety",
  "tags": ["Inspection", "OSHA", "Printable"],
  "description": "One-line summary",
  "sections": [{"name": "Rails and structure", "items": [{"text": "Side rails are straight…", "note": "optional detail"}]}],
  "faq": [{"q": "How often should ladders be inspected?", "a": "…"}],
  "sources": [{"title": "29 CFR 1910.23 — Ladders", "publisher": "OSHA", "url": "https://www.osha.gov/…"}],
  "reviewed": "2026-12-09",
  "updated": "2026-12-09"
}
```

`sources` and `reviewed` are empty for everyday checklists that do not rest on rules or official figures. A section `name` can be `null` when a checklist has no sections.

## Categories

| Category | Checklists |
|---|---|
| Pets | 50 |
| Travel | 33 |
| Vehicles | 27 |
| Home Organization | 23 |
| Health & Medical | 20 |
| Cleaning | 19 |
| Workplace Safety | 19 |
| Food & Kitchen | 18 |
| Marketing | 16 |
| Students & Study | 16 |
| HR & Hiring | 16 |
| Moving & Relocation | 15 |
| Business & Startup | 15 |
| Inspections | 15 |
| Home Maintenance | 15 |
| Maintenance & Quality | 14 |
| College & Career | 14 |
| Construction | 14 |
| Pregnancy & Baby | 13 |
| IT & Software | 11 |
| Self-Care & Wellness | 10 |
| Wedding | 10 |
| Emergency Preparedness | 10 |
| Teaching & Classroom | 10 |
| Back to School | 9 |
| Sales & Customer | 8 |
| Project Management | 8 |
| Diet & Nutrition | 8 |
| Recovery & Senior Care | 7 |
| Fitness & Exercise | 6 |
| Office Management | 6 |
| Personal Care | 4 |
| School Operations | 4 |
| Aviation | 2 |

## Attribution

Please credit like this, with a link to the checklist you used:

> Checklist from [ChecklistForge](https://checklistforge.com/checklist/ladder-inspection-checklist), CC BY 4.0

## Notes

- Checklists are practical starting points, not legal, medical, financial or safety advice. Rules differ by country, state, employer and manufacturer; follow the stricter one and check the cited source.
- Only curated library checklists are included. Nothing that users create on the site, and no account data of any kind, is in this dataset.
- Built from the public ChecklistForge API with `build.py`. Snapshot: 2026-12-22.
- Found a mistake? Open an issue with the checklist URL and the source that shows the fix.
