"""Install the Airframe SDK version that airframe.toml asks for.

Where the SDK comes from, in this order:
  1. AIRFRAME_SDK_SOURCE: a git URL, used as it is.
  2. The sibling folder ../airframe-platform, if it exists (local work).
  3. https://github.com/<owner>/airframe-platform.git (GitHub). The owner comes from
     GITHUB_REPOSITORY_OWNER, or from the git remote called origin.

If airframe-platform is private, set a token with read access to it in
AIRFRAME_READ_TOKEN (or AIRFRAME_CI_TOKEN). The token goes to git through
environment settings. It is never part of a command line.
"""

import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GITHUB = "https://github.com/"


def github_owner():
    owner = os.environ.get("GITHUB_REPOSITORY_OWNER")
    if owner:
        return owner
    result = subprocess.run(
        ["git", "remote", "get-url", "origin"], cwd=ROOT, capture_output=True, text=True
    )
    match = re.search(r"github\.com[:/]([^/]+)/", result.stdout)
    return match.group(1) if match else None


def sdk_source():
    explicit = os.environ.get("AIRFRAME_SDK_SOURCE")
    if explicit:
        return explicit
    sibling = ROOT.parent / "airframe-platform"
    if sibling.is_dir():
        return sibling.as_uri()
    owner = github_owner()
    if owner:
        return f"{GITHUB}{owner}/airframe-platform.git"
    sys.exit("Cannot find the SDK. Set AIRFRAME_SDK_SOURCE or clone airframe-platform next to this repository.")


def main():
    manifest = tomllib.loads((ROOT / "airframe.toml").read_text(encoding="utf-8"))
    version = manifest.get("sdk")
    if not version:
        sys.exit("airframe.toml has no 'sdk' value.")
    source = sdk_source()
    spec = f"git+{source}@sdk-v{version}"
    env = dict(os.environ)
    token = env.get("AIRFRAME_READ_TOKEN") or env.get("AIRFRAME_CI_TOKEN")
    if token and source.startswith(GITHUB):
        env["GIT_CONFIG_COUNT"] = "1"
        env["GIT_CONFIG_KEY_0"] = f"url.https://x-access-token:{token}@github.com/.insteadOf"
        env["GIT_CONFIG_VALUE_0"] = GITHUB
    print(f"Installing airframe {version} from {source} (tag sdk-v{version})")
    command = [sys.executable, "-m", "pip", "install", "--quiet", "--disable-pip-version-check", "--force-reinstall", "--no-deps", spec]
    return subprocess.run(command, env=env).returncode


if __name__ == "__main__":
    raise SystemExit(main())
