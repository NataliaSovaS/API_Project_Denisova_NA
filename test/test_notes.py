from api.notes_api import NotesApi


def test_get_notes(auth_headers, created_note):
    notes_api = NotesApi()
    response = notes_api.get_notes(headers = auth_headers)
    assert response.status_code == 200


def test_create_note(auth_headers, delete_all_notes, notes_ids):
    notes_api = NotesApi()
    response = notes_api.create_note(
        title="Test note",
        content="Test content",
        headers=auth_headers
    )
    assert response.status_code == 201
    notes_ids = notes_ids + [
        note["id"]
        for note in notes_api.get_notes(headers=auth_headers).json()
        if note["title"] == "Test note"
        and note["content"] == "Test content"
    ]
    delete_all_notes(notes_ids)


def test_delete_note(auth_headers, created_note):
    notes_api = NotesApi()
    response = notes_api.get_notes(headers=auth_headers)
    assert response.status_code == 200
    notes = response.json()
    assert len(notes) > 0
    note_id = notes[0]["id"]
    delete_response = notes_api.delete_note(
        note_id,
        headers=auth_headers
    )
    assert delete_response.status_code == 200
