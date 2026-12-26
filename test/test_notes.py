from api.notes_api import NotesApi


class TestGetNotes:
    """Тесты на GET /api/notes"""

    def test_get_notes_success(self, auth_headers, created_note):
        """200: Успешное получение заметок."""
        notes_api = NotesApi()
        response = notes_api.get_notes(headers=auth_headers)

        assert response.status_code == 200
        notes = response.json()
        assert isinstance(notes, list)
        assert any(n["id"] == created_note for n in notes)

    def test_get_notes_no_token(self):
        """401: Токен не указан."""
        notes_api = NotesApi()
        response = notes_api.get_notes()

        assert response.status_code == 401
        assert "Token is missing" in response.json()["message"]

    def test_get_notes_invalid_token(self):
        """403: Токен неверный или истек."""
        notes_api = NotesApi()
        headers = {"Authorization": "Bearer invalid_token_123"}
        response = notes_api.get_notes(headers=headers)

        assert response.status_code == 403
        assert "invalid or expired" in response.json()["message"].lower()


class TestCreateNote:
    """Тесты на POST /api/notes"""

    def test_create_note_success(self, auth_headers, delete_all_notes):
        """201: Заметка успешно создана."""
        notes_api = NotesApi()
        title = "Test note"
        content = "Test content"

        response = notes_api.create_note(
            title=title,
            content=content,
            headers=auth_headers
        )

        assert response.status_code == 201
        assert "message" in response.json()

        get_resp = notes_api.get_notes(headers=auth_headers)
        notes = get_resp.json()
        assert any(
            n["title"] == title and n["content"] == content
            for n in notes
        )

        delete_all_notes()

    def test_create_note_no_token(self):
        """401: Токен не указан."""
        notes_api = NotesApi()
        response = notes_api.create_note(
            title="Test",
            content="Test"
        )

        assert response.status_code == 401
        assert "Token is missing" in response.json()["message"]

    def test_create_note_invalid_token(self):
        """403: Токен неверный или истек."""
        notes_api = NotesApi()
        headers = {"Authorization": "Bearer invalid_token_123"}
        response = notes_api.create_note(
            title="Test",
            content="Test",
            headers=headers
        )

        assert response.status_code == 403
        assert "invalid or expired" in response.json()["message"].lower()


class TestDeleteNote:
    """Тесты на DELETE /api/notes/{id}"""

    def test_delete_note_success(self, auth_headers, created_note):
        """200: Заметка успешно удалена."""
        notes_api = NotesApi()
        note_id = created_note

        response = notes_api.delete_note(note_id, headers=auth_headers)
        assert response.status_code == 200

        get_resp = notes_api.get_notes(headers=auth_headers)
        notes = get_resp.json()
        assert not any(n["id"] == note_id for n in notes)

    def test_delete_note_no_token(self, created_note):
        """401: Токен не указан."""
        notes_api = NotesApi()
        response = notes_api.delete_note(created_note)  # Без headers

        assert response.status_code == 401
        assert "Token is missing" in response.json()["message"]

    def test_delete_note_invalid_token(self, created_note):
        """403: Токен неверный или истек."""
        notes_api = NotesApi()
        headers = {"Authorization": "Bearer invalid_token_123"}
        response = notes_api.delete_note(created_note, headers=headers)

        assert response.status_code == 403
        assert "invalid or expired" in response.json()["message"].lower()

    def test_delete_note_not_owned(self, auth_headers):
        """409: Заметка не принадлежит пользователю."""
        # Нужно создать заметку от другого пользователя (USER_2)
        from api.auth_api import AuthApi
        from utils.test_data import USER_2

        auth_api = AuthApi()
        resp = auth_api.login_user(USER_2["email"], USER_2["password"])
        assert resp.status_code == 200
        token_user2 = resp.json()["token"]
        headers_user2 = {"Authorization": f"Bearer {token_user2}"}

        notes_api = NotesApi()
        create_resp = notes_api.create_note(
            title="User2 note",
            content="User2 content",
            headers=headers_user2
        )
        assert create_resp.status_code == 201

        get_resp = notes_api.get_notes(headers=headers_user2)
        notes = get_resp.json()
        user2_note_id = None
        for note in notes:
            if note["title"] == "User2 note":
                user2_note_id = note["id"]
                break

        assert user2_note_id is not None

        delete_resp = notes_api.delete_note(user2_note_id, headers=auth_headers)
        assert delete_resp.status_code == 409
        assert "Not authorized" in delete_resp.json()["message"]

        notes_api.delete_note(user2_note_id, headers=headers_user2)
