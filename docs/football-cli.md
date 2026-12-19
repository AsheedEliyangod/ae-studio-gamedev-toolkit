# Football CLI

After installing with `python -m pip install .`, run:

```sh
ae-toolkit lanes examples/passing_scenario.json
ae-toolkit rank examples/passing_scenario.json
ae-toolkit predict --origin 0 0 --receiver 10 0 --velocity 0 1
```

The example uses meters and meters per second. Lane and ranking commands use static defenders; results are experimental, not calibrated match predictions.
