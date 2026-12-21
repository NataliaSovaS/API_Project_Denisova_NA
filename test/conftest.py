import pytest
from api.auth_api import AuthApi
from utils.test_data import USER_1
from api.notes_api import NotesApi

@pytest.fixture
def auth_headers():
    auth_api = AuthApi()
    response = auth_api.login_user(USER_1["email"], USER_1["password"])
    assert response.status_code == 200
    token = response.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    return headers

@pytest.fixture
def created_note(auth_headers):
    notes_api = NotesApi()
    response = notes_api.create_note(
        title="Test note_Natali",
        content="Test content_Natali",
        headers=auth_headers
    )
    assert response.status_code == 201

@pytest.fixture
def notes_ids(auth_headers):
    notes_api = NotesApi()
    response = notes_api.get_notes(headers=auth_headers)
    assert response.status_code == 200
    notes = response.json()
    ids = [note["id"] for note in notes]
    return ids

@pytest.fixture
def delete_all_notes(auth_headers):
    def _delete_all_notes(ids):
        notes_api = NotesApi()
        for note_id in ids:
            response = notes_api.delete_note(
                note_id,
                headers=auth_headers
            )
            assert response.status_code == 200
    return _delete_all_notes
