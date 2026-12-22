

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Union

from exceptions.custom_exceptions import StorageError


class StorageService:
    """Reads and writes lists of records in one data folder."""

    QUESTIONS_FILE = "questions.json"
    SAMPLE_QUESTIONS_FILE = "sample_questions.json"
    TOPICS_FILE = "topics.json"

    def __init__(self, data_dir: Union[str, Path]):
        self._data_dir = Path(data_dir)

    def load_questions(self) -> List[Dict[str, Any]]:
        """Return saved questions, or the samples on the first run."""
        if (self._data_dir / self.QUESTIONS_FILE).exists():
            return self._load(self.QUESTIONS_FILE)
        return self._load(self.SAMPLE_QUESTIONS_FILE)

    def save_questions(self, records: List[Dict[str, Any]]) -> None:
        """Replace the saved questions."""
        self._save(self.QUESTIONS_FILE, records)

    def load_topics(self) -> List[Dict[str, Any]]:
        """Return the saved subjects with their topics."""
        return self._load(self.TOPICS_FILE)

    def save_topics(self, records: List[Dict[str, Any]]) -> None:
        """Replace the saved subjects and topics."""
        self._save(self.TOPICS_FILE, records)

    def _load(self, file_name: str) -> List[Dict[str, Any]]:
        """Return the records in a file, or an empty list if missing."""
        path = self._data_dir / file_name
        try:
            records = json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        except (OSError, ValueError) as error:
            raise StorageError(f"Cannot read {path}: {error}") from error
        if not isinstance(records, list):
            raise StorageError(f"Cannot read {path}: expected a list.")
        return records

    def _save(self, file_name: str, records: List[Dict[str, Any]]) -> None:
        """Write to a temporary file first so a crash cannot lose data."""
        path = self._data_dir / file_name
        temporary = path.with_suffix(".tmp")
        try:
            self._data_dir.mkdir(parents=True, exist_ok=True)
            temporary.write_text(
                json.dumps(records, indent=2, ensure_ascii=False),
                encoding="utf-8")
            os.replace(temporary, path)
        except OSError as error:
            raise StorageError(f"Cannot save {path}: {error}") from error
