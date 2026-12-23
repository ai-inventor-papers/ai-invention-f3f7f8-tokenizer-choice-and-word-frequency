"""The standalone-fallback note of aii_json_validate_schema.py, run live.

The note prints when ``aii_lib`` is not importable -- the wrong-python failure
(bare ``python3`` instead of the skill venv python) that used to surface only as
an opaque ``jsonschema`` ImportError later in the run -- and stays silent on the
normal path and when ``AII_ABILITY_CLIENT_ENABLED=0`` pins the client off on
purpose.

Run for real: ``-S`` gives a python with no site-packages, so ``aii_lib`` is
unimportable without touching the test runner's own environment, and a stub
``aii_lib`` on ``PYTHONPATH`` plays the installed client for the normal path. The
script is run with no arguments: it reaches argparse after the module-level import
and exits there, so no schema library, ability server or network is involved.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = [pytest.mark.unit, pytest.mark.behaviour]

_SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "aii_json_validate_schema.py"
_NOTE = "aii-skill note: ability client not importable under"

#: A stand-in for the installed client: the real one attaches server metadata.
_STUB_ABILITY = """\
def aii_ability(*args, **kwargs):
    def _decorator(func):
        return func

    return _decorator
"""


def _base_env() -> dict[str, str]:
    """The runner's environment without anything that could import aii_lib."""
    env = dict(os.environ)
    env.pop("PYTHONPATH", None)
    env.pop("AII_ABILITY_CLIENT_ENABLED", None)
    return env


def _run(args: list[str], env: dict[str, str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, capture_output=True, text=True, env=env, timeout=60, check=False)


def test_fallback_prints_the_note_when_aii_lib_is_unimportable() -> None:
    # -S: no site-packages; -E: no ambient PYTHONPATH. aii_lib cannot resolve.
    result = _run([sys.executable, "-S", "-E", str(_SCRIPT)], _base_env())
    assert _NOTE in result.stderr, f"note missing on the standalone fallback:\n{result.stderr}"


def test_client_pinned_off_prints_no_note() -> None:
    env = _base_env()
    env["AII_ABILITY_CLIENT_ENABLED"] = "0"
    result = _run([sys.executable, "-S", "-E", str(_SCRIPT)], env)
    assert _NOTE not in result.stderr, f"note printed with the client pinned off:\n{result.stderr}"


def test_normal_path_prints_no_note(tmp_path: Path) -> None:
    stub = tmp_path / "aii_lib"
    (stub / "abilities").mkdir(parents=True)
    (stub / "__init__.py").write_text("", encoding="utf-8")
    (stub / "abilities" / "__init__.py").write_text("", encoding="utf-8")
    (stub / "abilities" / "aii_ability.py").write_text(_STUB_ABILITY, encoding="utf-8")
    env = _base_env()
    env["PYTHONPATH"] = str(tmp_path)
    # -S keeps site-packages out, PYTHONPATH carries the stub: the client imports.
    result = _run([sys.executable, "-S", str(_SCRIPT)], env)
    assert _NOTE not in result.stderr, f"note printed on the normal path:\n{result.stderr}"
