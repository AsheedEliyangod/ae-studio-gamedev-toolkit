# Real-world validation protocol

Use a local checkout and Python 3.10+. Do not upload private project data.

1. Run python -m unittest -v.
2. Install into a fresh virtual environment with python -m pip install .
3. Run ae-toolkit --help and ae-toolkit performance examples/frames.csv.
4. Run ae-toolkit doctor against a real Unity project and compare the reported editor version and package count with the project files.
5. Run ae-toolkit assets against a small asset directory and manually confirm one duplicate and one size warning.
6. Record OS, Python version, commit, commands, exit codes and redacted output.

No real-world project validation results are claimed yet. Report failures as well as successes.
