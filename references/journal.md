# Resume and record a research question

Use existing project records first. Read only the relevant project and question. Without a request to persist, summarize the handoff in chat. With permission to record, use the project's established format or the optional local Python helper. Use a separate directory per question such as research_memory/batching. Keep records in the authorized project location. No global memory edits, automatic uploads or background work.

Run from the skill folder with explicit project paths. Use Python 3.9+ and UTF-8. Supply an event JSON file outside the journal, e.g. in a temporary directory.

```powershell
python -X utf8 scripts/journal.py add "D:/project/research_memory/batching" "D:/temp/plan.json"
python -X utf8 scripts/journal.py show "D:/project/research_memory/batching"
```

Example input for a proposed experiment only:

```json
{
  "id": "T1",
  "kind": "plan",
  "question": "Does batching reduce launch cost?",
  "scope": "Fixed trace replay, matched point histories and hardware",
  "prediction": "H1 predicts lower inference time. H2 predicts a persistent serialization bottleneck.",
  "next": "Measure a synchronized baseline and set a variability threshold."
}
```

Use a new ID for every change. A plan may link to an earlier parent. For result, failure, revision or decision include the same core fields plus parent (existing ID), evidence (source location or observed error) and verdict (including scope and uncertainty). Add command, version, units, seed, raw paths, controls, tolerances and rejected alternatives as applicable. Preserve original predictions. A revision states what changed and predicts a fresh observation. Use failure for an invalid run and result for a valid negative finding. The helper validates structure and links only.

On resume, trace parent links across branches. Recheck paths, revisions, baseline comparability and superseded assumptions before relying on old evidence. Report unresolved conflicts. Avoid repeating a failed test unless the suspected cause changed. Summarize the current decision, failed paths, open branches and next discriminating observation. If a folder is unavailable or malformed, report the gap and preserve the files.
