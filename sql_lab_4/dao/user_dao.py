import mysql.connector
from db import get_db_connection

class UserDao:
    def get_all(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Users")
        users = cursor.fetchall()
        cursor.close()
        conn.close()
        return users

    def create(self, user_data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "INSERT INTO Users (name, email) VALUES (%s, %s)"
        cursor.execute(query, (user_data['name'], user_data['email']))
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id

    def update(self, user_id, user_data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "UPDATE Users SET email = %s WHERE user_id = %s"
        cursor.execute(query, (user_data['email'], user_id))
        conn.commit()
        cursor.close()
        conn.close()

    def delete(self, user_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "DELETE FROM Users WHERE user_id = %s"
        cursor.execute(query, (user_id,))
        conn.commit()
        cursor.close()
        conn.close()