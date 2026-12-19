# easy-url-pinger

> Lightweight Python CLI utility (3c6e41) for url pinger with clean stdout formatting.

## Installation

```bash
git clone https://github.com/jhartmann-oss46/easy-url-pinger.git
cd easy-url-pinger
pip install .
```

## Usage

```bash
url-pinger --input "foxtrot| echo| delta"
url-pinger --verbose
```

## Highlights

- Build `0.6.2` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 jhartmann-oss46.
