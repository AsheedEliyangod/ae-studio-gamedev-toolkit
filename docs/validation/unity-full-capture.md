# Unity full capture acceptance

2026-12-19. Separate Windows Unity test game; exporter source blob `ecfcf8dedcf37df03d628c4127afa13befa88674`.

Automatic export was observed in the Unity console before exiting Play Mode. The supplied CSV was inspected with Python: header exactly `frame_ms`, 3600 positive finite samples. Full capture gate passed.

| Metric | Result |
|---|---:|
| Frames | 3600 |
| Total frame time (s) | 7.77453800611 |
| Average FPS | 463.05002267 |
| 1% low FPS | 85.52370946 |
| P95 (ms) | 2.7535007 |
| P99 (ms) | 3.62999582 |
| Maximum (ms) | 108.271805 |
| Frames over 33.33 ms | 2 |
| Frames over 50 ms | 2 |

Metrics independently calculated using toolkit formulas. This is an exporter acceptance test, not a controlled optimization benchmark. Installed CLI, HTML rendering and Blender exporter acceptance remain pending. Raw CSV and private paths are not published.
