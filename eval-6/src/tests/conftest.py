from collections.abc import Generator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.api import api_app, get_modelo
from app.modelo import Modelo


@pytest.fixture
def db_temporal(tmp_path: Path) -> Path:
    db_file = tmp_path / "test_dramelly.db"
    Modelo(sqlite_path=db_file)
    return db_file


@pytest.fixture
def client(db_temporal: Path) -> Generator[TestClient, None, None]:
    def override_modelo() -> Modelo:
        return Modelo(sqlite_path=db_temporal)

    api_app.dependency_overrides[get_modelo] = override_modelo
    with TestClient(api_app) as c:
        yield c
    api_app.dependency_overrides.clear()
