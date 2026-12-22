"""Tests for saving and loading JSON files."""

import pytest

from exceptions.custom_exceptions import StorageError
from services.storage_service import StorageService


def test_missing_files_load_as_empty(storage):
    assert storage.load_questions() == []
    assert storage.load_topics() == []


def test_records_survive_a_restart(storage, tmp_path):
    storage.save_questions([{"text": "سوال"}])
    assert StorageService(tmp_path).load_questions() == [{"text": "سوال"}]
    assert [path.name for path in tmp_path.iterdir()] == ["questions.json"]


def test_samples_are_used_only_until_questions_are_saved(storage, tmp_path):
    (tmp_path / "sample_questions.json").write_text('[{"id": "sample"}]')
    assert storage.load_questions() == [{"id": "sample"}]
    storage.save_questions([])
    assert storage.load_questions() == []


@pytest.mark.parametrize("content", ["", "{broken", '{"not": "a list"}'])
def test_corrupt_file_is_reported_and_kept(storage, tmp_path, content):
    path = tmp_path / "questions.json"
    path.write_text(content)
    with pytest.raises(StorageError):
        storage.load_questions()
    assert path.read_text() == content


def test_failed_save_is_reported(tmp_path):
    blocker = tmp_path / "file"
    blocker.write_text("a file, not a folder")
    with pytest.raises(StorageError):
        StorageService(blocker).save_topics([])
