# UPS Runtime Estimator

<p align="center"><img src="assets/banner.svg" alt="UPS Runtime Estimator animated banner" width="100%"></p>

**A transparent UPS runtime estimator using battery voltage, amp-hours, load, efficiency and a configurable usable-capacity factor.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

Battery labels alone do not tell you how long a load may run. This calculator shows the assumptions behind a rough energy-based estimate instead of presenting a single unexplained number.

## Features

- Calculates nominal battery energy from volts and amp-hours.
- Applies explicit inverter-efficiency and usable-capacity factors.
- Rejects impossible values and reports the assumptions used.
- Supports JSON output for comparing scenarios.

## Requirements and run

Python 3.10 or newer. No package installation or API key is required.

```bash
python3 main.py --volts 24 --ah 9 --load-w 90 --efficiency 0.82 --usable 0.65\npython3 main.py --volts 12 --ah 7 --load-w 45 --json
```

## Example

```text\nNominal energy: 216.0 Wh\nEstimated usable energy: 115.1 Wh\nEstimated runtime: 76.7 minutes\n```

## Layout and tests

- `main.py` — application and CLI
- `tests/test_main.py` — unit tests
- `assets/banner.svg` — animated README artwork
- `.github/workflows/tests.yml` — CI test workflow

```bash
python3 -m unittest discover -s tests -v
```

## Notes

This is a simplified energy estimate, not a manufacturer discharge curve or a safety specification. Actual runtime depends on battery age, temperature, load profile and the UPS model. Do not use it to size mains wiring or bypass equipment safeguards.

## Contributing

Include a small, non-sensitive fixture for parser changes and tests for new behavior.

## License

MIT. See [LICENSE](LICENSE).
