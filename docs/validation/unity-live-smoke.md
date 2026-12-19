# Unity live exporter smoke test

Date: 2026-12-19

Environment: Windows, Unity 6000.6.8f1 (editor title observed), separate test game. Exporter source blob: `ecfcf8dedcf37df03d628c4127afa13befa88674`.

## Observed results

- Exact repository exporter installed and attached to a dedicated validation GameObject.
- Editor console returned zero errors before entering Play Mode.
- Play Mode entered and exited successfully.
- On exiting Play Mode, Unity logged `Frame report: [local path omitted]/frames-[unique identifier].csv`.

## Limitations

CSV bytes, sample count, numeric validity and CLI analysis have not yet been independently inspected. The report log is evidence of the export code reaching its success path, not proof of the full 3600-sample acceptance gate. No performance improvement is claimed. No private game assets or local paths are included. Blender and visual report acceptance remain pending.
