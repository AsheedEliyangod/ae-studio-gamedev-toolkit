# Unified CLI

Run from the repository root with Python 3.10+.

```sh
python ae_toolkit.py doctor /path/to/UnityProject
python ae_toolkit.py performance examples/frames.csv
python ae_toolkit.py assets /path/to/Assets
python ae_toolkit.py pass 20
python ae_toolkit.py release . README.md LICENSE
```

Doctor reads the editor version and validates the shape of the package manifest. It does not resolve packages or run Unity. Exit status 1 indicates doctor issues or missing release files; asset findings are informational. Invalid command inputs exit with status 2.
