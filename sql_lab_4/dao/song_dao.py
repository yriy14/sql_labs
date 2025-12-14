from db import get_db_connection
from domain.song import Song

class SongDAO:
    # --- CRUD: READ ALL ---
    def find_all(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM Songs"
        cursor.execute(query)
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return [Song(**row) for row in result]

    # --- CRUD: CREATE ---
    def create(self, song):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "INSERT INTO Songs (title, price, genre_id, Album_id) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (song.title, song.price, song.genre_id, song.album_id))
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id

    # --- CRUD: UPDATE ---
    def update(self, song_id, title, price):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "UPDATE Songs SET title = %s, price = %s WHERE song_id = %s"
        cursor.execute(query, (title, price, song_id))
        conn.commit()
        cursor.close()
        conn.close()

    # --- CRUD: DELETE ---
    def delete(self, song_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "DELETE FROM Songs WHERE song_id = %s"
        cursor.execute(query, (song_id,))
        conn.commit()
        cursor.close()
        conn.close()

    # --- 1:M (Пісні конкретного альбому) ---
    def find_by_album(self, album_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        # Для кожного альбому вивести пісні
        query = "SELECT * FROM Songs WHERE Album_id = %s"
        cursor.execute(query, (album_id,))
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return [Song(**row) for row in result]

    # --- M:M (Пісні у плейлисті) ---
    def find_by_playlist(self, playlist_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        # JOIN запит через стикувальну таблицю Playlist_songs
        query = """
            SELECT s.* FROM Songs s
            JOIN Playlist_songs ps ON s.song_id = ps.song_id
            WHERE ps.playlist_id = %s
        """
        cursor.execute(query, (playlist_id,))
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return [Song(**row) for row in result]