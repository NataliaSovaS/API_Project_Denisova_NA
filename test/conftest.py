import pytest
from api.auth_api import AuthApi
from api.notes_api import NotesApi
from utils.test_data import USER_1


@pytest.fixture
def auth_headers():
    """Логинит пользователя и возвращает заголовки с Bearer-токеном."""
    auth_api = AuthApi()
    response = auth_api.login_user(USER_1["email"], USER_1["password"])
    assert response.status_code == 200, f"Логин не удался: {response.text}"
    token = response.json()["token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def created_note(auth_headers):
    """
    Создаёт заметку, находит её ID через GET (т.к. POST id не возвращает),
    отдаёт ID тесту, а после теста — удаляет.
    """
    notes_api = NotesApi()
    title = "Test note_Natali"
    content = "Test content_Natali"

    create_resp = notes_api.create_note(
        title=title,
        content=content,
        headers=auth_headers
    )
    assert create_resp.status_code == 201, f"Создание не удалось: {create_resp.text}"

    get_resp = notes_api.get_notes(headers=auth_headers)
    assert get_resp.status_code == 200
    notes = get_resp.json()

    note_id = None
    for note in notes:
        if note["title"] == title and note["content"] == content:
            note_id = note["id"]
            break

    assert note_id is not None, "Не удалось найти ID созданной заметки в списке"

    yield note_id

    del_resp = notes_api.delete_note(note_id, headers=auth_headers)
    assert del_resp.status_code in [200, 404]


@pytest.fixture
def delete_all_notes(auth_headers):
    """
    Возвращает функцию, которая удалит ВСЕ заметки пользователя.
    """

    def _delete_all():
        notes_api = NotesApi()
        response = notes_api.get_notes(headers=auth_headers)
        if response.status_code == 200:
            notes = response.json()
            for note in notes:
                notes_api.delete_note(note["id"], headers=auth_headers)

    return _delete_all
