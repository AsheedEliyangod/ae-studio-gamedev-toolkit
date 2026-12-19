# AE Studio GameDev Toolkit

Open-source, local-first diagnostics for game developers. Inspect Unity projects, analyze frame-time captures, review mesh budgets and experiment with football simulation algorithms using Python.

**Status:** pre-release development. MIT licensed. Python 3.10+. No third-party runtime dependencies.

## Quick start

```sh
git clone --branch dev/v0.1.0 https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit.git
cd ae-studio-gamedev-toolkit
python -m pip install .
ae-toolkit --help
ae-toolkit performance examples/frames.csv
```

## Try a complete example

Follow the [reproducible benchmark demo](docs/benchmark-demo.md) to compare two synthetic frame-time captures and generate an offline HTML report. No game engine is required for this example.

## Command reference

| Command | Purpose |
| --- | --- |
| doctor PROJECT | Unity project configuration |
| assets DIRECTORY | Duplicate and oversized files |
| references PROJECT | Potential unresolved Unity GUIDs |
| mesh REPORT.json | Triangle budgets |
| performance FRAMES.csv | FPS and frame-time statistics |
| compare BASE.csv NEW.csv | Performance changes |
| report BASE.csv NEW.csv OUTPUT.html | Offline visual comparison |
| health PROJECT OUTPUT.html | Combined project diagnostics |
| release DIRECTORY FILE [FILE ...] | Required release files |
| pass DISTANCE | Rolling ball model |
| predict --origin X Y --receiver X Y --velocity X Y | Receiver prediction |
| lanes SCENARIO.json | Static passing lane analysis |
| rank SCENARIO.json | Candidate pass ranking |
| intercept SCENARIO.json | Dynamic interception model |

Use `ae-toolkit COMMAND --help` for options.

## Engine integrations

- [Unity and Blender exporters](docs/engine-exporters.md)
- [Engine acceptance protocol](docs/engine-acceptance.md)
- [HTML performance reports](docs/html-reports.md)
- [Project health reports](docs/health-report.md)
- [Football scenarios](docs/football-cli.md)

## Testing and limitations

Run `python -m unittest -v`. [GitHub Actions](https://github.com/AsheedEliyangod/ae-studio-gamedev-toolkit/actions) tests Windows, Linux and macOS with Python 3.10 and 3.12. Check the run for the exact revision you use. The Unity exporter passed a [3,600-frame live capture](docs/validation/unity-full-capture.md). Blender exporter acceptance is deferred to v0.2.0; its script is an experimental preview. Browser visual verification remains pending.

Unity reference scanning is heuristic. Football models are simplified experiments, not a complete match engine. Reports may contain local asset names and paths; review before sharing. Use trusted local inputs. No proprietary Soccer FC assets are included.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md). Reproducible bug reports and small tested contributions are welcome.

## License

[MIT](LICENSE).
