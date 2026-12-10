# Application Configuration Loader

## Problem Overview

A service loads JSON configuration with `Config.from_dict()`, ignoring extra unknown keys (logging a warning) so upgrades don't crash the service, serializing via `asdict()`, and creating modified copies via `dataclasses.replace()`.

## Sample Run

```powershell
uv run python features\t10-dataclasses\t10-p04-application-configuration-loader\config_loader.py
```

```text
WARNING: ignoring unknown config keys: extra
Config(host='prod.db', port=5432, debug=False, tags=[])
True
```

## Code Quality Checks

```powershell
uv run ruff check features\t10-dataclasses\t10-p04-application-configuration-loader
uv run mypy features\t10-dataclasses\t10-p04-application-configuration-loader\config_loader.py
```

## Industry Relevance

Using `fields()`, `asdict()`, and `replace()` makes configuration loaders resilient to schema evolution across deployments.
