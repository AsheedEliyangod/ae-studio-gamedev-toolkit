# AE Studio GameDev Toolkit

**Find performance bottlenecks, inspect game assets and validate builds — without expensive tooling.**

A free, open-source, local-first collection of 14 command-line utilities for independent game developers, students and small studios. Built with Python, with Unity integration and experimental football simulation tools.

[![Tests](https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit/actions/workflows/tests.yml)
[![Package validation](https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit/actions/workflows/package.yml/badge.svg?branch=main)](https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit/actions/workflows/package.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**Version 0.1.0 public beta candidate** · Windows, Linux and macOS · Zero third-party runtime dependencies

[Quick start](#quick-start) · [Features](#what-can-it-do) · [Examples](#try-it-in-two-minutes) · [Validation](#validation-and-limitations) · [Contribute](#contributing)

## Why this toolkit?

Game developers often need to answer practical questions before shipping: Why is my game stuttering? Did my optimization actually help? Which assets are too large? Are required build files missing?

AE Studio GameDev Toolkit brings these checks into one reproducible CLI. It runs locally, does not require an account or API key, and produces results you can use in development reviews and automated workflows.

## What can it do?

| Area | Capabilities |
| --- | --- |
| Performance | Average FPS, 1% low FPS, p95/p99 frame times, maximum frame time and hitch counts |
| Optimization | Compare baseline and candidate captures; generate offline HTML reports |
| Unity diagnostics | Inspect project configuration, packages and potential unresolved GUID references |
| Asset management | Identify duplicate files, oversized assets and meshes exceeding triangle budgets |
| Release preparation | Check required files and generate combined project health reports |
| Football research | Model rolling passes, moving receivers, passing lanes, pass ranking and interception risk |

## Quick start

Install Python 3.10 or newer and Git, then run:

```sh
git clone https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit.git
cd ae-studio-gamedev-toolkit
python -m pip install .
ae-toolkit --help
```

No game engine is required for the included examples. Installation is currently from source; this README does not assume a published PyPI package.

## Try it in two minutes

```sh
ae-toolkit performance examples/frames.csv
ae-toolkit compare examples/benchmark_baseline.csv examples/benchmark_candidate.csv
ae-toolkit report examples/benchmark_baseline.csv examples/benchmark_candidate.csv demo-report.html
```

Open the generated HTML file in your browser. Reports are local and refuse to overwrite an existing output file.

### Example performance comparison

| Metric | Baseline | Candidate |
| --- | ---: | ---: |
| Average FPS | 41.67 | 56.82 |
| 1% low FPS | 25.00 | 41.67 |
| p95 frame time | 40 ms | 24 ms |
| p99 frame time | 40 ms | 24 ms |

These are **synthetic demonstration inputs**, not measured optimization gains in a real game. Reproduce them using the [benchmark walkthrough](docs/benchmark-demo.md).

## Command reference

| Command | Usage |
| --- | --- |
| doctor | `ae-toolkit doctor PROJECT` |
| assets | `ae-toolkit assets DIRECTORY` |
| references | `ae-toolkit references PROJECT` |
| mesh | `ae-toolkit mesh REPORT.json` |
| performance | `ae-toolkit performance FRAMES.csv` |
| compare | `ae-toolkit compare BASE.csv NEW.csv` |
| report | `ae-toolkit report BASE.csv NEW.csv OUTPUT.html` |
| health | `ae-toolkit health PROJECT OUTPUT.html` |
| release | `ae-toolkit release DIRECTORY FILE [FILE ...]` |
| pass | `ae-toolkit pass DISTANCE` |
| predict | `ae-toolkit predict --origin X Y --receiver X Y --velocity X Y` |
| lanes | `ae-toolkit lanes SCENARIO.json` |
| rank | `ae-toolkit rank SCENARIO.json` |
| intercept | `ae-toolkit intercept SCENARIO.json` |

Run `ae-toolkit COMMAND --help` for detailed options.

## Engine integrations

### Unity — live capture verified

Copy [FrameTimeExporter.cs](integrations/unity/FrameTimeExporter.cs) into your Unity project's Assets folder, attach it to an empty GameObject and enter Play mode. The component records frame intervals and writes a CSV under Unity's persistent data directory.

Analyze the resulting file using `ae-toolkit performance path/to/frames.csv`. For representative performance measurements, capture from a standalone player on target hardware.

### Blender — experimental preview

The [mesh exporter](integrations/blender/export_mesh_report.py) generates evaluated triangle counts from a saved Blender scene. Analyze the JSON using `ae-toolkit mesh path/to/report.json`. Engine-side exporter acceptance is deferred to v0.2.0.

### Football simulation lab

```sh
ae-toolkit pass 20
ae-toolkit predict --origin 0 0 --receiver 10 0 --velocity 0 1
ae-toolkit lanes examples/passing_scenario.json
ae-toolkit rank examples/passing_scenario.json
ae-toolkit intercept examples/interception.json
```

These simplified models are intended for experimentation and reproducible tests, not as a complete football match engine.

## Validation and limitations

| Validation | Evidence |
| --- | --- |
| Cross-platform tests | [Six successful jobs on the release candidate](https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit/actions/runs/50520534865) |
| Package build and isolated installation | [Successful package validation](https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit/actions/runs/50520534904) |
| Live Unity capture | [3,600-frame validation report](docs/validation/unity-full-capture.md) |

Run the test suite locally with `python -m unittest -v`. CI tests Python 3.10 and 3.12 on Windows, Linux and macOS. Check the workflow for the exact revision you use.

This is an early beta. Unity reference scanning is heuristic; Blender exporter acceptance, browser visual verification, real-data installed CLI verification and comprehensive security auditing remain pending. Use trusted local inputs and review reports for private paths and asset names before sharing. No proprietary Soccer FC assets are included.

## Documentation

- [Quickstart](docs/quickstart.md)
- [Architecture](docs/architecture.md)
- [Engine exporters](docs/engine-exporters.md)
- [HTML reports](docs/html-reports.md)
- [Project health reports](docs/health-report.md)
- [Football CLI](docs/football-cli.md)
- [Validation protocol](docs/validation.md)
- [Changelog](CHANGELOG.md)

## Roadmap

- **v0.1.0:** Core diagnostics, performance analysis, Unity capture and football experiments.
- **Planned:** Blender acceptance, improved report presentation, broader regression coverage and developer feedback-driven improvements.

## Contributing

This is a newly launched independent open-source project. Real-world feedback is especially valuable.

Found a bug or have a feature idea? [Open an issue](https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit/issues/new/choose). Small, tested pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) before contributing or reporting a security concern.

## License and maintainer

Released under the [MIT License](LICENSE).

Maintained by [Asheed Eliyangod](https://github.com/AsheedEliyangod), founder of AE Studio.
