import json
import shutil
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE.parent

FILES = {
    "chemistry": {
        "bank": DATA / "subjects/chemistry.json",
        "verified": BASE / "updatedchem.json",
    },
    "physics": {
        "bank": DATA / "subjects/physics.json",
        "verified": BASE / "updatedphysics.json",
    },
}


def load_json(path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def prepare_update(subject, paths):
    bank_path = paths["bank"]
    verified_path = paths["verified"]

    if not bank_path.exists() or not verified_path.exists():
        raise FileNotFoundError(
            f"Missing file for {subject}: {bank_path} or {verified_path}"
        )

    bank = load_json(bank_path)
    verified = load_json(verified_path)

    if not isinstance(bank, list) or not isinstance(verified, list):
        raise ValueError(f"{subject}: Expected JSON arrays.")

    by_id = {q["id"]: q for q in bank}

    if len(by_id) != len(bank):
        raise ValueError(f"{subject}: Duplicate IDs in original bank.")

    seen = set()
    counts = {
        "verified": 0,
        "corrected": 0,
        "manual_review": 0,
    }

    for rec in verified:
        qid = rec.get("id")

        if qid in seen:
            raise ValueError(f"{subject}: Duplicate verified ID: {qid}")
        seen.add(qid)

        if qid not in by_id:
            raise ValueError(f"{subject}: Unknown question ID: {qid}")

        status = rec.get("answer_status")

        if status == "manual_review":
            counts["manual_review"] += 1
            continue

        if status not in ("verified", "corrected"):
            raise ValueError(
                f"{subject}: Unexpected status '{status}' for {qid}"
            )

        answer = rec.get("verified_answer")
        explanation = rec.get("explanation")

        if answer not in by_id[qid].get("options", []):
            raise ValueError(
                f"{subject}: Answer doesn't match options for {qid}: {answer}"
            )

        if not isinstance(explanation, str) or not explanation.strip():
            raise ValueError(f"{subject}: Missing explanation for {qid}")

        by_id[qid]["correct_answer"] = answer
        by_id[qid]["explanation"] = explanation
        counts[status] += 1

    return bank_path, bank, counts


def main():
    timestamp = time.strftime("%Y%m%d-%H%M%S")

    # Validate BOTH subjects before modifying either file.
    plans = []

    for subject, paths in FILES.items():
        plans.append(
            (subject, *prepare_update(subject, paths))
        )

    # Create backups first.
    for subject, bank_path, bank, counts in plans:
        backup = bank_path.with_name(
            bank_path.name + f".bak.{timestamp}"
        )
        shutil.copy2(bank_path, backup)
        print(f"{subject.upper()} backup: {backup}")

    # Write updated banks.
    for subject, bank_path, bank, counts in plans:
        temp = bank_path.with_suffix(".tmp")

        with temp.open("w", encoding="utf-8") as f:
            json.dump(bank, f, ensure_ascii=False, indent=2)
            f.write("\n")

        temp.replace(bank_path)

        print(f"\n{subject.upper()} UPDATED")
        print(f"Verified: {counts['verified']}")
        print(f"Corrected: {counts['corrected']}")
        print(f"Manual review skipped: {counts['manual_review']}")
        print(f"Total questions preserved: {len(bank)}")

    print("\nMERGE COMPLETE!")


if __name__ == "__main__":
    main()
