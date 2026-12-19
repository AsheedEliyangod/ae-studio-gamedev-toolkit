# Reproducible performance demo

These small CSV fixtures are synthetic, not measurements from Unity or Blender. They demonstrate the analysis workflow without private project data.

```sh
ae-toolkit performance examples/benchmark_baseline.csv
ae-toolkit performance examples/benchmark_candidate.csv
ae-toolkit compare examples/benchmark_baseline.csv examples/benchmark_candidate.csv
ae-toolkit report examples/benchmark_baseline.csv examples/benchmark_candidate.csv benchmark.html
```

Expected baseline: 5 frames, mean 24 ms, average FPS 41.6667, p95 and p99 40 ms, 1% low 25 FPS. Candidate: 5 frames, mean 17.6 ms, average FPS 56.8182, p95 and p99 24 ms, 1% low 41.6667 FPS. Average FPS improves about 36.36% in this illustrative fixture. These numbers are not evidence of real engine optimization. Open benchmark.html locally; choose a new output name for subsequent runs.

For actual benchmarking, capture equivalent workloads using the Unity exporter, record hardware and engine versions, repeat captures, and disclose variability.
