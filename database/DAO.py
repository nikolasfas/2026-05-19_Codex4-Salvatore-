from database.DB_connect import DBConnect
from model.artist import Artist
from model.genre import Genre


class DAO():
    @staticmethod
    def getAllGenre():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select *
                    from genre g  
                    order by Name asc"""

        cursor.execute(query)
        res = []
        for row in cursor:
            res.append(Genre(**row))

        cursor.close()
        conn.close()
        return res

    @staticmethod
    def getAllArtists(GenreId, K):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select a2.ArtistId , a2.Name 
                    from invoice i , invoiceline i2 , track t , album a , artist a2 
                    where i.InvoiceId = i2.InvoiceId 
                    and i2.TrackId = t.TrackId 
                    and t.AlbumId = a.AlbumId 
                    and a.ArtistId = a2.ArtistId 
                    and t.GenreId = %s
                    group by a2.ArtistId 
                    having count(distinct i.CustomerId) >= %s"""

        cursor.execute(query, (GenreId, K,))
        res = []
        for row in cursor:
            res.append(Artist(**row))

        cursor.close()
        conn.close()
        return res

    @staticmethod
    def getClinets4Artist(GenreId, ArtistId):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select distinct i.CustomerId 
                    from invoice i , invoiceline i2 , track t , album a , artist a2 
                    where i.InvoiceId = i2.InvoiceId 
                    and i2.TrackId = t.TrackId 
                    and t.AlbumId = a.AlbumId 
                    and a.ArtistId = a2.ArtistId 
                    and t.GenreId = %s
                    and a2.ArtistId = %s"""

        cursor.execute(query, (GenreId, ArtistId,))
        res = []
        for row in cursor:
            res.append(row["CustomerId"])

        cursor.close()
        conn.close()
        return res

    @staticmethod
    def getPlaylists4Artist(GenreId, ArtistId):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select distinct p.PlaylistId 
                    from playlisttrack p , track t , album a , artist a2 
                    where p.TrackId = t.TrackId 
                    and t.AlbumId = a.AlbumId 
                    and a.ArtistId = a2.ArtistId 
                    and t.GenreId = %s
                    and a2.ArtistId = %s"""

        cursor.execute(query, (GenreId, ArtistId,))
        res = []
        for row in cursor:
            res.append(row["PlaylistId"])

        cursor.close()
        conn.close()
        return res

    @staticmethod
    def getTracks4Artist(GenreId, ArtistId):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select distinct i.TrackId  
                    from invoiceline i  , track t , album a , artist a2 
                    where i.TrackId = t.TrackId 
                    and t.AlbumId = a.AlbumId 
                    and a.ArtistId = a2.ArtistId 
                    and t.GenreId = %s
                    and a2.ArtistId = %s"""

        cursor.execute(query, (GenreId, ArtistId,))
        res = []
        for row in cursor:
            res.append(row["TrackId"])

        cursor.close()
        conn.close()
        return res

