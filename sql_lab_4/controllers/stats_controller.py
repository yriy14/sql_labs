from flask import Blueprint, jsonify
from db import get_db_connection

stats_bp = Blueprint('stats_bp', __name__)

# Запит M:1 (Показати всі альбоми конкретного Артиста)
@stats_bp.route('/artists/<int:artist_id>/albums', methods=['GET'])
def get_artist_albums(artist_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # З'єднуємо таблиці, щоб вивести назву альбому і рік
    query = """
        SELECT a.title, a.release_year 
        FROM Albums a
        WHERE a.artist_id = %s
    """
    cursor.execute(query, (artist_id,))
    result = cursor.fetchall()
    conn.close()
    return jsonify(result)

# Запит M:M (Показати всі пісні в конкретному Плейлисті)
@stats_bp.route('/playlists/<int:playlist_id>/songs', methods=['GET'])
def get_playlist_songs(playlist_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Складний JOIN через стикувальну таблицю Playlist_songs
    query = """
        SELECT s.title, s.price, g.name as genre
        FROM Songs s
        JOIN Playlist_songs ps ON s.song_id = ps.song_id
        JOIN Genres g ON s.genre_id = g.genre_id
        WHERE ps.playlist_id = %s
    """
    cursor.execute(query, (playlist_id,))
    result = cursor.fetchall()
    conn.close()
    return jsonify(result)