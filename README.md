# AE Studio GameDev Toolkit

Dependency-free Python utilities for game developers. Early development candidate; not yet a stable release.

## Quick start

Requires Python 3.10+. Clone this repository and run commands from its root.

```sh
python toolkit.py doctor /path/to/UnityProject
python toolkit.py performance examples/frames.csv
python asset_validator.py /path/to/Assets
python football_lab.py 20 --deceleration 1.5 --arrival-speed 2
python release_checker.py . README.md LICENSE
python -m unittest -v
```

## Features and scope

| Utility | Purpose | Limitation |
|---|---|---|
| Project doctor | Required Unity paths | Not a build test |
| Performance | Average FPS and p95 frame time | CSV input only |
| Asset validator | Exact duplicates and large files | No license verification |
| Football lab | Idealized rolling pass | No collisions or tactical AI |
| Release checker | Required nonempty files | Not a release certification |

All utilities are read-only. No API keys or paid services are required.

See [quickstart](docs/quickstart.md), [modules](docs/modules.md), [contributing](CONTRIBUTING.md) and [changelog](CHANGELOG.md).

## License

MIT. Independent tools; no commercial Soccer FC assets or source code included.
