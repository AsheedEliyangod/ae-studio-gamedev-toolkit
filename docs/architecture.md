# Architecture

The `ae_toolkit.py` CLI dispatches to standalone Python modules. Diagnostics read local project files and return dictionaries. Report modules render escaped HTML and create new output files without overwriting existing reports. Engine exporters produce CSV or JSON inputs. Football modules use simplified planar models independently of any game engine.

Keep engine adapters separate from analysis. Add deterministic unit tests for new calculations and preserve existing CLI contracts. Live engine acceptance is tracked separately from synthetic tests.
