"""Tests for run_settings.py: the folders of a run and its works."""

import json
from pathlib import Path

import pytest

import run_settings

SETTINGS = {
    "sheets": "runs/a/sheets",
    "prompts": "runs/a/prompts",
    "dossiers": "d",
    "codings": "c",
    "first_stage": "scope",
}


def _write(run: Path, settings: dict[str, str]) -> Path:
    (run / "works.json").write_text(json.dumps({"settings": settings, "works": []}), encoding="utf-8")
    return run


def test_the_folders_are_relative_to_the_project_root(tmp_path: Path) -> None:
    settings = run_settings.read_settings(_write(tmp_path, SETTINGS))
    assert settings.sheets == run_settings.ROOT / "runs/a/sheets"
    assert (run_settings.ROOT / "runs/shared/code/run_settings.py").exists()


def test_a_missing_setting_is_an_error_not_a_default(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="no setting dossiers"):
        run_settings.read_settings(_write(tmp_path, {k: v for k, v in SETTINGS.items() if k != "dossiers"}))


@pytest.mark.parametrize("folder", ["works/codings", "works", "runs/../works/codings"])
def test_codings_never_go_to_the_folder_of_the_genetics_batches(tmp_path: Path, folder: str) -> None:
    with pytest.raises(ValueError, match="inside works/"):
        run_settings.read_settings(_write(tmp_path, SETTINGS | {"codings": folder}))


def test_the_settings_of_a_new_run_keep_its_dossiers_in_it() -> None:
    run = run_settings.ROOT / "runs/x"
    assert run_settings.make_settings(run, "enrich") == {
        "sheets": "runs/shared/sheets",
        "prompts": "runs/shared/prompts",
        "dossiers": "runs/x/dossiers",
        "codings": "runs/shared/codings",
        "first_stage": "enrich",
    }


GOOD = {
    "imdb_id": "tt1",
    "title": "Film",
    "type": "film",
    "year": 1950,
    "stories": "all",
    "leads": [],
    "double_coded": True,
}


def test_the_works_of_a_run_come_from_a_file_and_not_from_the_entries() -> None:
    assert run_settings.parse_works([GOOD | {"sample": "x"}]) == [GOOD]


@pytest.mark.parametrize(
    ("works", "error"),
    [
        ([{k: v for k, v in GOOD.items() if k != "type"}], "work 1: missing type"),
        ([GOOD, GOOD], "tt1 twice"),
        ([GOOD | {"type": "movie"}], "tt1: type 'movie' is not film, episode or series"),
        ([GOOD | {"type": "series", "stories": "ivf"}], "tt1: stories 'ivf' is not all or a field"),
        ([GOOD | {"leads": "Pilot"}], "tt1: leads must be a list of texts"),
        ([GOOD | {"stories": "medical"}], "tt1: only a series is coded for some of its stories"),
        ([GOOD | {"double_coded": "yes"}], "tt1: double_coded must be true or false"),
    ],
    ids=["missing key", "twice", "type", "stories", "leads", "stories of a film", "double_coded"],
)
def test_a_broken_list_of_works_is_an_error(works: list[dict[str, object]], error: str) -> None:
    with pytest.raises(ValueError, match=error):
        run_settings.parse_works(works)


def test_an_unknown_first_stage_is_an_error(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="first_stage 'facts' is not scope or enrich"):
        run_settings.read_settings(_write(tmp_path, SETTINGS | {"first_stage": "facts"}))
