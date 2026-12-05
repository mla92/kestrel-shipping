# kestrel-shipping

A plugin that finds late shipments and alerts the ops channel.

Part of the Airframe demo. This is a fictional customer of the Airframe platform.

## Operations

- `flag_late_shipments`: find open tickets whose title starts with `late:` and send one message to the ops channel (in `helpers.py`).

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
