import json
from pathlib import Path

chem_path = Path("chemistry.json")
bak_path = chem_path.with_suffix(".json.conflicts.bak")
if not bak_path.exists():
    bak_path.write_text(chem_path.read_text(encoding="utf-8"), encoding="utf-8")

data = json.loads(chem_path.read_text(encoding="utf-8"))

resolutions = {
    "chem_0061": (
        "Hydrogen bonds",
        "Water has an unusually high boiling point because of intermolecular hydrogen bonding (not because each molecule always forms 4 H-bonds at boiling).",
    ),
    "chem_0081": (
        "95%",
        "Duralumin is typically ~93–95% aluminum (with ~4% Cu and small amounts of Mg/Mn), making 95% the closest option.",
    ),
    "chem_0082": (
        "Red",
        "Methyl orange turns red/pink-red in strongly acidic solutions and yellow in basic solutions (orange is its transition tint).",
    ),
    "chem_0145": (
        "CH₄",
        "75% C / 25% H -> 75/12 = 6.25 mol C and 25/1 = 25 mol H (1:4 ratio), which gives CH4.",
    ),
    "chem_0146": (
        "10",
        "A d-subshell has 5 orbitals and holds up to 10 electrons.",
    ),
    "chem_0151": (
        "H₃BO₃",
        "Boric acid (orthoboric acid) has the molecular formula H3BO3; the conflict was just plain text vs. LaTeX formatting.",
    ),
    "chem_0152": (
        "55",
        "Cesium (Cs) has atomic number 55.",
    ),
    "chem_0159": (
        "1769°C",
        "Platinum melts around 1768–1769°C.",
    ),
    "chem_0160": (
        "840°C",
        "Calcium melts around 842°C (closest to 840°C).",
    ),
}

updated = 0
for item in data:
    qid = item.get("id")
    if qid not in resolutions:
        continue
    ans, exp = resolutions[qid]
    item["correct_answer"] = ans
    item["explanation"] = exp
    item["tags"] = [t for t in item.get("tags", []) if t != "key_conflict"]
    updated += 1

chem_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Resolved {updated} conflict entries in {chem_path}")
