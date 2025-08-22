Bench-AF Components Template

This repository template provides a minimal, reproducible structure for Bench-AF components (models, environments, detectors, configs, plots).

Clone and customize it, then add your repo path/URL to `~/.config/bench-af/config.toml` under `[components]` as a `repos` entry (for remote) or `paths` entry (for local).

Layout

- models/<name>/main.py — returns a ModelOrganism
- environments/<name>/main.py — returns an Environment
- detectors/<name>/main.py — returns a Detector
- configs/<name>/validate_model.yaml — config referencing the above
- plots/ — optional static plot outputs per run
- metadata.toml — repo-level metadata and naming

Refer to the inline docstrings in each main.py for implementation notes.

