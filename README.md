# nano-metric-collector

> Lightweight Python CLI utility (e188dd) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/brooke-murphy-builds/nano-metric-collector.git
cd nano-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "prism, amber, foxtrot"
metric-collector --verbose
```

## Highlights

- Build `0.5.7` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 brooke-murphy-builds.
