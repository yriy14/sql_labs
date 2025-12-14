from flask import Blueprint, jsonify, request
from services.song_service import SongService

song_bp = Blueprint('song_bp', __name__)
service = SongService()

# 1. GET ALL (Вивід усіх)
@song_bp.route('/songs', methods=['GET'])
def get_songs():
    return jsonify(service.get_all_songs())

# 2. POST (Вставка)
@song_bp.route('/songs', methods=['POST'])
def add_song():
    data = request.json
    new_id = service.create_song(data)
    return jsonify({"message": "Song created", "id": new_id}), 201

# 3. PUT (Оновлення)
@song_bp.route('/songs/<int:song_id>', methods=['PUT'])
def update_song(song_id):
    data = request.json
    service.update_song(song_id, data)
    return jsonify({"message": "Song updated"})

# 4. DELETE (Видалення)
@song_bp.route('/songs/<int:song_id>', methods=['DELETE'])
def delete_song(song_id):
    service.delete_song(song_id)
    return jsonify({"message": "Song deleted"})

# 5. Зв'язок 1:M (Пісні з альбому X)
@song_bp.route('/albums/<int:album_id>/songs', methods=['GET'])
def get_album_songs(album_id):
    return jsonify(service.get_songs_by_album(album_id))

# 6. Зв'язок M:M (Пісні з плейлиста X)
@song_bp.route('/playlists/<int:playlist_id>/songs', methods=['GET'])
def get_playlist_songs(playlist_id):
    return jsonify(service.get_songs_in_playlist(playlist_id))