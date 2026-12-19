import glob, json, os, re
from collections import Counter

os.makedirs("organized_bank", exist_ok=True)

def norm_q(q):
    return re.sub(r"\W+", " ", (q or "").lower()).strip()

def load_rows():
    rows = []
    for path in sorted(glob.glob("*.json") + glob.glob("*.jsonl")):
        if os.path.dirname(path):
            continue
        with open(path, encoding="utf-8", errors="replace") as f:
            txt = f.read().strip()
        if not txt:
            continue
        try:
            data = json.loads(txt)
            if isinstance(data, list):
                for item in data:
                    if isinstance(item, dict):
                        item["_src"] = path
                        rows.append(item)
                continue
        except json.JSONDecodeError:
            pass
        for line in txt.splitlines():
            s = line.strip()
            if not s or s.startswith(("```", "==>", "COUNT:")):
                continue
            try:
                item = json.loads(s)
                if isinstance(item, dict):
                    item["_src"] = path
                    rows.append(item)
            except json.JSONDecodeError:
                continue
    return rows

def resolve_answer(item, opts):
    if item.get("correct_answer"):
        return item["correct_answer"], item.get("key_status", "verified")
    ans = item.get("answer")
    if isinstance(ans, str) and ans.upper() in {"A", "B", "C", "D", "E"}:
        idx = ord(ans.upper()) - 65
        if idx < len(opts):
            return opts[idx], item.get("key_status", "verified")
    return None, item.get("key_status", "missing")

raw = load_rows()
merged = {}

for r in raw:
    subj = (r.get("subject") or r.get("section") or "Miscellaneous").strip()
    q = (r.get("question") or "").strip()
    key = (subj.lower(), norm_q(q))

    raw_opts = r.get("options") or {}
    opts = list(raw_opts.values()) if isinstance(raw_opts, dict) else list(raw_opts)
    ans_text, status = resolve_answer(r, opts)

    tags = list(r.get("tags") or [])
    if len(set(opts)) < len(opts):
        tags.append("duplicate_option")
    if status in {"missing", "conflict", "merged_unverified"}:
        tags.append(f"key:{status}")
    if r.get("needs_image"):
        tags.append("needs_image")

    if key not in merged:
        merged[key] = {
            "id": "",
            "subject": subj,
            "topic": (r.get("topic") or "General / Unclassified").strip(),
            "question": q,
            "options": opts,
            "correct_answer": ans_text,
            "explanation": r.get("explanation") or ("Answer key missing; verify against source PDF." if not ans_text else ""),
            "source_pdf": r.get("source_file") or r.get("source_pdf") or r.get("_src", ""),
            "tags": sorted(set(tags)),
        }
    else:
        cur = merged[key]
        cur["tags"] = sorted(set(cur["tags"] + ["merged_duplicate"]))
        if cur["correct_answer"] and ans_text and cur["correct_answer"] != ans_text:
            cur["tags"] = sorted(set(cur["tags"] + ["key_conflict"]))
            if not cur["explanation"].startswith("[CONFLICT:"):
                cur["explanation"] = f"[CONFLICT: {cur['correct_answer']} vs {ans_text}] " + cur["explanation"]
        elif not cur["correct_answer"] and ans_text:
            cur["correct_answer"] = ans_text
            cur["tags"] = [t for t in cur["tags"] if t != "key:missing"] + ["key:merged_unverified"]

out = []
for i, item in enumerate(merged.values(), 1):
    item["id"] = f"q{i}"
    out.append(item)

with open("organized_bank/jsmu_combined_bank.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)

eng_lr = [x for x in out if x["subject"].lower() in {"english", "logical reasoning"}]
with open("organized_bank/jsmu_eng_lr_only.json", "w", encoding="utf-8") as f:
    json.dump(eng_lr, f, indent=2, ensure_ascii=False)

print("Total:", len(out), "| Eng+LR:", len(eng_lr))
print("Subjects:", Counter(x["subject"] for x in out))
print("Flagged tags:", Counter(t for x in out for t in x["tags"] if t.startswith(("key:", "duplicate", "conflict"))))
