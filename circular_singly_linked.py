from nodes import Node

class CircularSinglyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
    def add_song(self, song):
        current = self.head

        if current is not None:
            while True:
                if current.data.song_id == song.song_id:
                    raise ValueError("u already hAVE THIS SONG IN Your playlist")

                current = current.next

                if current == self.head:
                    break

        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next = self.head
            self.current = new_node

        else:
            self.tail.next = new_node
            self.tail = new_node
            self.tail.next = self.head

        self.size += 1
    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty no song is here")
            return

        current = self.head

        while True:
            print(current.data.title, "-", current.data.artist)

            current = current.next

            if current == self.head:
                break
    def next_song(self):
        if self.current is None:
            print("Playlist is empty no song is here")

        else:
            self.current = self.current.next
            print("Now playing:", self.current.data.title)
    def current_song(self):
        if self.current is None:
            print("Playlist is empty no song is here")
        else:
            print("Current song:", self.current.data.title)
            print("Artist:", self.current.data.artist)
    def search_song(self, title):
        if self.head is None:
            print("Playlist is empty no song is here")
            return

        current = self.head

        while True:
            if current.data.title.lower() == title.lower():
                print("The song is:", current.data.title)
                return

            current = current.next

            if current == self.head:
                break

        print("Sorry, the song is not found")
    def remove_song(self, song_id):
        if self.head is None:
            print("Playlist is empty no song is here")
            return

        current = self.head
        previous = self.tail

        while True:
            if current.data.song_id == song_id:
                if current == self.head and current == self.tail:
                    self.head = None
                    self.tail = None
                    self.current = None

                else:
                    previous.next = current.next

                    if current == self.head:
                        self.head = current.next

                    if current == self.tail:
                        self.tail = previous

                    if current == self.current:
                        self.current = current.next

                    self.tail.next = self.head

                current.next = None
                self.size -= 1
                print("Song removed")
                return

            previous = current
            current = current.next

            if current == self.head:
               break

        print("Song not found")
    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            raise IndexError("Incorrect position")

        if self.size > 0:
            current = self.head

            while True:
                if current.data.song_id == song.song_id:
                    raise ValueError("Duplicate song ID")

                current = current.next

                if current == self.head:
                    break

        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next = self.head
            self.current = new_node

        elif position == 0:
            new_node.next = self.head
            self.head = new_node
            self.tail.next = self.head

        else:
            current = self.head

            for i in range(position - 1):
                current = current.next

            new_node.next = current.next
            current.next = new_node

            if position == self.size:
                self.tail = new_node

        self.size += 1
    def total_duration(self):
        total = 0
        current = self.head

        if current is None:
            return 0

        while True:
            total += current.data.duration
            current = current.next

            if current == self.head:
                break

        print("Total time taken:", total, "seconds")
        return total
    def reverse_playlist(self):
        if self.head is None or self.head == self.tail:
            return

        previous = self.tail
        current = self.head

        self.tail = self.head

        while True:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

            if current == self.head:
                break

        self.head = previous
        self.tail.next = self.head
