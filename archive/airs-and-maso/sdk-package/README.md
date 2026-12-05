# AIRS SDK (archived)

The reference Python toolkit for the earlier AIRS framework and MASO: guardrails, judge, PACE circuit breaker, agent identity and delegation, tool policy, telemetry and risk classification. It is **not maintained** and is not published to PyPI.

The documentation is in [`../sdk/`](../sdk/README.md). Run the commands it gives from this folder:

```bash
cd archive/airs-and-maso/sdk-package
pip install -e ".[dev]"
python -m pytest tests/ -v
python examples/quickstart.py
```
