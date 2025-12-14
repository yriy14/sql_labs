class Song:
    # ЗВЕРНИ УВАГУ: останній аргумент тепер Album_id (з великої літери)
    def __init__(self, song_id, title, price, genre_id, Album_id):
        self.song_id = song_id
        self.title = title
        self.price = price
        self.genre_id = genre_id
        self.album_id = Album_id  

    def to_dict(self):
        return {
            "song_id": self.song_id,
            "title": self.title,
            "price": float(self.price),
            "genre_id": self.genre_id,
            "album_id": self.album_id
        }