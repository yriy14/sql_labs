import mysql.connector
from db import get_db_connection

class SongDao:
    def get_all(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Songs")
        songs = cursor.fetchall()
        cursor.close()
        conn.close()
        return songs

    def create(self, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "INSERT INTO Songs (title, price, genre_id, album_id) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (data['title'], data['price'], data['genre_id'], data['album_id']))
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id

    def update(self, song_id, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        # Приклад оновлення ціни та назви
        query = "UPDATE Songs SET title = %s, price = %s WHERE song_id = %s"
        cursor.execute(query, (data['title'], data['price'], song_id))
        conn.commit()
        cursor.close()
        conn.close()

    def delete(self, song_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "DELETE FROM Songs WHERE song_id = %s"
        cursor.execute(query, (song_id,))
        conn.commit()
        cursor.close()
        conn.close()