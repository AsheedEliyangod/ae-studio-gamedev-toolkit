# Unity CSV smoke-test results

2026-12-19. Follow-up to [runtime smoke test](unity-live-smoke.md).

The user supplied the generated CSV. All 751 samples were positive and finite, with exactly one frame_ms column. Metrics were calculated independently using the formulas in toolkit.py.

| Metric | Result |
|---|---:|
| Frames | 751 |
| Total frame time (s) | 10.2169464 |
| Average FPS | 73.5053284 |
| 1% low FPS | 0.9612952 |
| P95 (ms) | 3.89060378 |
| P99 (ms) | 11.5929995 |
| Maximum (ms) | 7100.707 |
| Frames over 33.33 ms | 4 |
| Frames over 50 ms | 4 |

The long frame is retained, not filtered. Its cause is unknown. This is a partial capture stopped by exiting Play Mode, not a full 3600-frame acceptance test or a representative performance benchmark. No optimization claim is made. The installed CLI has not yet been run against this capture. Raw data and local paths are not published. Next: full capture, CLI and HTML validation, and Blender exporter validation.
