# Instructions for Copilot

This repository is an Airframe plugin. It has `airframe.toml`, `plugin.py`, and `tests/`.

## Commands

- Install the SDK version that `airframe.toml` asks for: `python tools/install_sdk.py`
- Run the tests: `python -m pytest`
- Check the plugin: `airframe check`

Run the install command again each time you change `sdk` in `airframe.toml`.
The SDK is installed from the `airframe-platform` repository. If the install fails
because the network is blocked, still make the change and say so in the pull request.
CI will run the tests.

## Rules

- Keep each change small and focused.
- Do not edit files in `.github/workflows/`.
- Do not change what the tests expect to make them pass.
- Use Python 3.11 or newer. Do not add dependencies.
