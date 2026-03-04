from lib.album import Album

class AlbumRepository:
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute('SELECT * from albums')
        albums = []
        for row in rows:
            item = Album(row["id"], row["title"], row["release_date"], row["artist_id"])
            albums.append(item)
        return albums
    
    def create(self, album):
        self._connection.execute("INSERT INTO albums (title, release_date, artist_id) VALUES (%s, %s, %s)", 
                                 [album.title, album.release_date, album.artist_id])
        return None