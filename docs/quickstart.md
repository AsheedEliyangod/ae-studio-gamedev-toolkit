# Quickstart

Requires Python 3.10 or newer; no third-party dependencies.

Run `python toolkit.py doctor /path/to/UnityProject` to check expected project paths. Exit code 1 means paths are missing. This is a structural check, not a build validation.

Run `python toolkit.py performance examples/frames.csv` to calculate average FPS and nearest-rank p95 frame time from a CSV with a `frame_ms` column.

Run `python -m unittest -v` to execute tests.

These utilities do not modify game projects. Asset validation, football simulation and release checks are planned, not implemented yet.
