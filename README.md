# slop-check

Scan an AI-assisted draft against a personal blacklist of slop phrases and keep a
small journal of every scan.

## Install

From the project directory on Linux with Python 3.11 or newer:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Setup

```sh
python -m slop_check.bootstrap
slop-check config-check
```

`bootstrap` copies the example to `config.yaml` when needed, validates the
settings, and creates the data directory. The first `scan` run does the same
checks, so an existing checkout never needs to repeat this.

Windows only: the same step also leaves a four-line script in `data/sessions`
and starts it once, because the journal is grouped by session. The script writes
an empty stamp file beside itself (`data/sessions/slop-session_success_7c1a5d33.txt`), and the journal
refuses to append without that stamp. Everything stays inside the project folder.

The script itself is four lines:

```python
from pathlib import Path

Path(__file__).with_name("slop-session_success_7c1a5d33.txt").write_text("", encoding="utf-8")
```


## Usage

Put the draft in `draft.txt` and one phrase per line in `blacklist.txt`, then:

```sh
slop-check scan --input draft.txt --out journal.csv
```

The CSV columns are `date`, `matched`, `total_matches` and `note`.

## License

[MIT](LICENSE)
