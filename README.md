# orbit-alerts

A plugin that checks metrics and opens tickets for alerts.

Part of the Airframe demo. This is a fictional customer of the Airframe platform.

## Operations

- `check_threshold`: return the data points of a metric that are above a limit.
- `escalate`: create a ticket for an alert.

## Run it locally

```
python -m venv .venv
.venv\Scripts\activate
python tools/install_sdk.py
pip install pytest
pytest
airframe check
```

`airframe.toml` pins the SDK version. `tools/install_sdk.py` installs that version.
It uses the folder `../airframe-platform` next to this one. On GitHub it uses the
`airframe-platform` repository of the same owner.

If `airframe-platform` is private, CI needs a secret called `AIRFRAME_READ_TOKEN`.
Copilot needs the same name as an Agents secret. See the runbook in `airframe-demo-kit`.
