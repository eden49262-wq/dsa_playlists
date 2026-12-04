class Song():
    def __init__(self,song_id,title,artist,album,duration):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title is needed") 
        if song_id is None or song_id == "":
            raise ValueError("Song ID is needed")
        if not isinstance(artist, str) or not artist.strip():
            raise ValueError("Artist name is needed")
        if not isinstance(album, str) or not album.strip():
            raise ValueError("Album nameis needed")
        if duration is None:
            raise ValueError("Duration or time takenis needed")
        
        if type(duration) is not int or duration <= 0:
            raise ValueError("Duration has to be a positive integer")
        if type(song_id) not in (int, str):
            raise ValueError("Song ID has to be integer or a string")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
