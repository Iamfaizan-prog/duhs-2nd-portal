# JSMU MCQ Bank — Dev Notes

Single-file static app. `index.html` + optional `data/` folder. No build, no backend.

## Add a new question file

1. Create `data/your-bank.json` (JSON array of questions, schema below).
2. Add filename to `data/manifest.json`:
   ```json
   { "files": ["jsmu-2025.json", "your-bank.json"] }
