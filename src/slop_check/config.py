from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml


class ConfigError(RuntimeError):
    pass


@dataclass(frozen=True)
class Config:
    data_dir: Path


def load_config(path: Path) -> Config:
    if not path.is_file():
        raise ConfigError(f"missing config: {path}")
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict):
        raise ConfigError("config must be a mapping")
    data_dir = Path(str(raw.get("data_dir", "data")))
    if not data_dir.is_absolute():
        data_dir = (path.parent / data_dir).resolve()
    return Config(data_dir=data_dir)
