from api.base_api import BaseApi


class NotesApi(BaseApi):
    ENDPOINT = "api/notes"

    def create_note(self, title=None, content=None, **kwargs):
        data = {"title": title, "content": content}
        return self.post(self.ENDPOINT, json=data, **kwargs)

    def get_notes(self, **kwargs):
        return self.get(self.ENDPOINT, **kwargs)

    def delete_note(self, id_note, **kwargs):
        return self.delete(self.ENDPOINT, id_note, **kwargs)
