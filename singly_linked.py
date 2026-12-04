from nodes import Node
class SinglyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
    def add_song(self, song):
        current = self.head
        while current is not None:
            if current.data.song_id == song.song_id:
                raise ValueError("Duplicate song ID is not allowed cuz you already have this song")
            current = current.next
        new_node = Node(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
    def display_playlist(self):
        current = self.head
        while current is not None:
            print(current.data.title, "-", current.data.artist)
            current = current.next
    def next_song(self):
        if self.current is None:
            print("No song is here cuz your playlist is empty")

        elif self.current.next is None:
            print("this is the last song in this playlist")

        else:
            self.current = self.current.next
            print("Now playing:", self.current.data.title)
    def current_song(self):
        if self.current is None:
            print("no song is here cuz your playlist is empty")
        else:
            print("Current song:", self.current.data.title)
            print("Artist:", self.current.data.artist)
    def search_song(self, title):
        current = self.head
        flag = False
        while current is not None:
            if current.data.title.lower()==title.lower():
                print("the song is: " + current.data.title)
                flag = True
            current=current.next
                
        if not flag:
            print("sorry the song is not found")
    def remove_song(self, song_id):
        pre = None
        current = self.head

        while current is not None:
            if current.data.song_id == song_id:

                succ = current.next

                if pre is None:
                    self.head = current.next
                else:
                    pre.next = current.next

                if current == self.tail:
                    self.tail = pre

                if current == self.current:
                    if succ is not None:
                        self.current = succ
                    else:
                        self.current = pre
                current.next = None
                self.size -= 1
                print("Song is removed succesfully")
                return

            pre = current
            current = current.next

        print("Song not found")
    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            raise IndexError("Incorrect position")
        
        current = self.head
        while current is not None:
            if current.data.song_id == song.song_id:
                raise ValueError("Duplicate song ID is not allowed cuz you already have this song")
            current = current.next

        new_node = Node(song)

        if position == 0:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node
                self.current = new_node

        else:
            current = self.head
            for i in range(position - 1):
                current = current.next

            new_node.next = current.next
            current.next = new_node

            if new_node.next is None:
                self.tail = new_node

        self.size += 1   
    def total_duration(self):
        total = 0
        current = self.head

        while current is not None:
            total += current.data.duration
            current = current.next

        print("Total time taken or duration:", total, "seconds")
        return total
    def reverse_playlist(self):
        if self.head is None or self.head.next is None:
            return

        previous = None
        current = self.head

        self.tail = self.head

        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
 
        self.head = previous
        print("Playlist is reversed ")

        