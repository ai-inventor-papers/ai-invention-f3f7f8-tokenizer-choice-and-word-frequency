"""The aii-json validators' path check: the caller's workspace and /tmp are
allowed beside the skill's own project root; anything else stays refused.

run_FYkiftF0pdL1 (macOS Lume guest): every validator call failed with "must be
under the project directory or /tmp" -- the check compared the resolved input
against an unresolved ``/tmp`` (a symlink to ``/private/tmp`` on macOS, so no
resolved path ever starts with it) and against the skill repo's own root,
never the agent's workspace under ``/Volumes/aii-sNNNNN/work/...``.

The cores are called directly with ``aii_lib`` (and, for the validator,
``jsonschema``) stubbed, so no ability server or schema library is touched.
"""

import importlib.util
import json
import sys
import tempfile
import types
from pathlib import Path

import pytest

pytestmark = [pytest.mark.unit, pytest.mark.behaviour]

_SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def _stub(name: str, **attrs) -> types.ModuleType:
    module = types.ModuleType(name)
    for key, value in attrs.items():
        setattr(module, key, value)
    return module


def _installed(monkeypatch, name: str, module: types.ModuleType) -> None:
    """Put ``module`` at ``sys.modules[name]`` for the duration of the test."""
    monkeypatch.setitem(sys.modules, name, module)


def _load_script(monkeypatch, name: str):
    """Load a skill script from ``scripts/`` with its optional imports stubbed."""

    def _aii_ability(*_args, **_kwargs):
        def _decorator(func):
            return func

        return _decorator

    ability_mod = _stub("aii_lib.abilities.aii_ability", aii_ability=_aii_ability)
    abilities_mod = _stub("aii_lib.abilities", aii_ability=ability_mod)
    _installed(monkeypatch, "aii_lib", _stub("aii_lib", abilities=abilities_mod))
    _installed(monkeypatch, "aii_lib.abilities", abilities_mod)
    _installed(monkeypatch, "aii_lib.abilities.aii_ability", ability_mod)
    spec = importlib.util.spec_from_file_location(name, _SCRIPTS / f"{name}.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _jsonschema_stub() -> types.ModuleType:
    class ValidationError(Exception):
        pass

    class SchemaError(Exception):
        pass

    return _stub(
        "jsonschema",
        validate=lambda **_kwargs: None,
        ValidationError=ValidationError,
        SchemaError=SchemaError,
    )


@pytest.fixture
def format_core(monkeypatch):
    return _load_script(monkeypatch, "aii_json_format_mini_preview").core_json_format


@pytest.fixture
def validate_core(monkeypatch):
    _installed(monkeypatch, "jsonschema", _jsonschema_stub())
    return _load_script(monkeypatch, "aii_json_validate_schema").core_json_validate


def _remove(*paths: Path) -> None:
    for path in paths:
        path.unlink(missing_ok=True)


SEL_PAYLOAD = {"datasets": [{"dataset": "d", "examples": [{"input": "x", "output": "x"}]}]}


def test_format_accepts_input_under_tmp(format_core, tmp_path):
    """A file under /tmp is allowed even where /tmp resolves elsewhere (macOS)."""
    with tempfile.NamedTemporaryFile(
        "w", dir="/tmp", suffix=".json", delete=False, encoding="utf-8"
    ) as handle:
        json.dump([{"a": 1}], handle)
        given = Path(handle.name)
    try:
        result = format_core(input_file=str(given))
        assert result.get("success") is True, result
    finally:
        stem = given.stem
        _remove(
            given, *[given.parent / f"{kind}_{stem}.json" for kind in ("full", "mini", "preview")]
        )


def test_format_accepts_input_under_cwd_workspace(format_core, tmp_path, monkeypatch):
    """The agent's workspace is its cwd: an input there is the project directory."""
    workspace = tmp_path / "work" / "run_x" / "iter_1"
    workspace.mkdir(parents=True)
    given = workspace / "method_out.json"
    json.dump([{"a": 1}, {"b": 2}], given.open("w"))
    monkeypatch.chdir(workspace)
    try:
        result = format_core(input_file=str(given))
        assert result.get("success") is True, result
    finally:
        _remove(
            given, *[workspace / f"{kind}_method_out.json" for kind in ("full", "mini", "preview")]
        )


def test_validate_accepts_input_under_tmp(validate_core, tmp_path):
    with tempfile.NamedTemporaryFile(
        "w", dir="/tmp", suffix=".json", delete=False, encoding="utf-8"
    ) as handle:
        json.dump(SEL_PAYLOAD, handle)
        given = Path(handle.name)
    try:
        result = validate_core(format_type="exp_sel_data_out", file_path=str(given))
        assert result.get("success") is True, result
    finally:
        _remove(given)


def test_validate_accepts_input_under_cwd_workspace(validate_core, tmp_path, monkeypatch):
    workspace = tmp_path / "work" / "run_x"
    workspace.mkdir(parents=True)
    given = workspace / "sel.json"
    json.dump(SEL_PAYLOAD, given.open("w"))
    monkeypatch.chdir(workspace)
    result = validate_core(format_type="exp_sel_data_out", file_path=str(given))
    assert result.get("success") is True, result


def test_validate_accepts_workspace_dir_with_relative_file(validate_core, tmp_path):
    """A relative file_path resolves against the workspace_dir the caller passes."""
    workspace = tmp_path / "work" / "run_x"
    workspace.mkdir(parents=True)
    json.dump(SEL_PAYLOAD, (workspace / "sel.json").open("w"))
    result = validate_core(
        format_type="exp_sel_data_out", file_path="sel.json", workspace_dir=str(workspace)
    )
    assert result.get("success") is True, result


@pytest.mark.parametrize("which", ["format", "validate"])
def test_input_outside_every_root_stays_refused(
    which, format_core, validate_core, tmp_path, monkeypatch
):
    """The protection the check was written for: no path is allowed at large."""
    workspace = tmp_path / "work"
    outside = tmp_path / "elsewhere"
    workspace.mkdir()
    outside.mkdir()
    given = outside / "secret.json"
    json.dump(SEL_PAYLOAD, given.open("w"))
    monkeypatch.chdir(workspace)
    if which == "format":
        result = format_core(input_file=str(given))
    else:
        result = validate_core(format_type="exp_sel_data_out", file_path=str(given))
    assert result.get("success") is False
    assert "must be under the project directory or /tmp" in result.get("error", "")
