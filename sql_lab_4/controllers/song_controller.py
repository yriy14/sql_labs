from flask import Blueprint, jsonify, request
from services.song_service import SongService

song_bp = Blueprint('song_bp', __name__)
song_service = SongService()

@song_bp.route('/songs', methods=['GET'])
def get_songs():
    return jsonify(song_service.get_all_songs())

@song_bp.route('/songs', methods=['POST'])
def create_song():
    data = request.json
    # Передаємо дані: title, price, genre_id, album_id
    new_id = song_service.create_song(data)
    return jsonify({"message": "Song created", "id": new_id}), 201

@song_bp.route('/songs/<int:song_id>', methods=['PUT'])
def update_song(song_id):
    data = request.json
    song_service.update_song(song_id, data)
    return jsonify({"message": "Song updated"})

@song_bp.route('/songs/<int:song_id>', methods=['DELETE'])
def delete_song(song_id):
    song_service.delete_song(song_id)
    return jsonify({"message": "Song deleted"})