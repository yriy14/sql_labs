from dao.song_dao import SongDAO
from domain.song import Song

class SongService:
    def __init__(self):
        self.dao = SongDAO()

    def get_all_songs(self):
        songs = self.dao.find_all()
        return [song.to_dict() for song in songs]

    def create_song(self, data):
            new_song = Song(
                song_id=None,
                title=data['title'],
                price=data['price'],
                genre_id=data['genre_id'],
                Album_id=data['Album_id']
            )
            return self.dao.create(new_song)

    def update_song(self, song_id, data):
        self.dao.update(song_id, data['title'], data['price'])

    def delete_song(self, song_id):
        self.dao.delete(song_id)

    def get_songs_by_album(self, album_id):
        songs = self.dao.find_by_album(album_id)
        return [song.to_dict() for song in songs]

    def get_songs_in_playlist(self, playlist_id):
        songs = self.dao.find_by_playlist(playlist_id)
        return [song.to_dict() for song in songs]