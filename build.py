"""Build the open ChecklistForge dataset from the public API.

Only curated library checklists (is_template) that are already published are
included; the anonymous API hides scheduled ones. No user, creator or account
fields are read or written. Run: python3 build.py
"""
import csv, json, time, urllib.request

API = "https://touch.ninosaur.com/checklist/checklists/"
SITE = "https://checklistforge.com/checklist/"
UA = {"User-Agent": "checklistforge-dataset-build"}


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA)))


slugs, page = [], 1
while True:
    r = get(f"{API}?is_template=true&page_size=1000&page={page}")
    slugs += [c["id_string"] for c in r["results"]]
    if len(r["results"]) < 1000:
        break
    page += 1

records = []
for slug in sorted(set(slugs)):
    c = get(f"{API}{slug}/")
    if not c.get("is_template") or c.get("status") != "public":
        continue
    sections, cur = [], None
    for it in sorted(c.get("items") or [], key=lambda i: i.get("position", 0)):
        name = it.get("section") or None
        if cur is None or (name and name != cur["name"]):
            cur = {"name": name, "items": []}
            sections.append(cur)
        item = {"text": it["content"]}
        if it.get("note"):
            item["note"] = it["note"]
        cur["items"].append(item)
    records.append({
        "slug": slug,
        "name": c["name"],
        "url": SITE + slug,
        "pdf": SITE + slug,
        "category": (c.get("category") or {}).get("name"),
        "tags": [t["name"] for t in c.get("tags") or []],
        "description": c.get("description") or "",
        "sections": sections,
        "faq": [{"q": f["q"], "a": f["a"]} for f in c.get("faq") or []],
        "sources": [{k: s.get(k) for k in ("title", "publisher", "url")} for s in c.get("sources") or []],
        "reviewed": c.get("reviewed"),
        "updated": (c.get("updated") or "")[:10],
    })
    time.sleep(0.2)

for r in records:
    r.pop("pdf")
json.dump(records, open("data/checklists.json", "w"), ensure_ascii=False, indent=1)
with open("data/checklists.jsonl", "w") as f:
    for r in records:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open("data/items.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["slug", "checklist", "category", "section", "item", "note", "url"])
    for r in records:
        for s in r["sections"]:
            for it in s["items"]:
                w.writerow([r["slug"], r["name"], r["category"], s["name"] or "", it["text"], it.get("note", ""), r["url"]])
print(len(records), "checklists,", sum(len(s["items"]) for r in records for s in r["sections"]), "items,",
      sum(1 for r in records if r["sources"]), "with sources")
