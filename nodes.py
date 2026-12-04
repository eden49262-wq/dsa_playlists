from music import Song
class Node:
    def __init__(self, song):
        self.data = song
        self.next = None
        self.prev = None
