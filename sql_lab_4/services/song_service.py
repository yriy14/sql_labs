from dao.song_dao import SongDao

class SongService:
    def __init__(self):
        self.dao = SongDao()

    def get_all_songs(self):
        return self.dao.get_all()

    def create_song(self, data):
        # Тут можна додати перевірку (наприклад, чи ціна > 0)
        return self.dao.create(data)

    def update_song(self, song_id, data):
        self.dao.update(song_id, data)

    def delete_song(self, song_id):
        self.dao.delete(song_id)