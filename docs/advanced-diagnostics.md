# Advanced diagnostics

`ae-toolkit compare baseline.csv candidate.csv` compares FPS and frame latency. Use matching hardware, scene, settings and capture duration. Positive FPS changes and negative latency changes generally indicate improvement.

`ae-toolkit references /path/to/UnityProject` lists unresolved GUID candidates in selected YAML assets. It scans local metadata and available package cache, not Unity's asset database. Missing packages, built-in resources and external references can cause false positives; binary assets and fileID mismatches are not checked. Never delete or repair assets automatically based on this report.
