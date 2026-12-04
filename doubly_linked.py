from nodes import Node
class DoublyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
    def add_song(self, song):
        current = self.head
        while current is not None:
            if current.data.song_id == song.song_id:
                raise ValueError("Duplicate song ID is not allowed here cuz u already have this song")
            current = current.next
        new_node = Node(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.prev = self.tail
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
            print("No song is here ")

        elif self.current.next is None:
            print("this is the last song")

        else:
            self.current = self.current.next
            print("Now playing:", self.current.data.title)
    def previous_song(self):
        if self.current is None:
            print("No song is here ")
        
        elif self.current.prev is None:
            print("Here is your first song")

        else:
            self.current = self.current.prev
            print("Current playing:", self.current.data.title)

    def current_song(self):
        if self.current is None:
            print("playlist is empty")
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
                if self.head is not None:
                    self.head.prev = None

                if succ is not None:
                    succ.prev = pre
                if current == self.tail:
                    self.tail = pre
                if current == self.current:
                    if succ is not None:
                        self.current = succ
                    else:
                        self.current = pre
                current.next = None
                current.prev = None
                self.size -= 1
                print("Song removed ")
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
                raise ValueError("Duplicate song ID")
            current = current.next

        new_node = Node(song)

        if position == 0:
            new_node.next = self.head

            if self.head is not None:
                self.head.prev = new_node
            self.head = new_node

            if self.tail is None:
                self.tail = new_node
                self.current = new_node

        else:
            current = self.head
            for i in range(position - 1):
                current = current.next

            new_node.next = current.next
            new_node.prev = current

            if current.next is not None:
                current.next.prev = new_node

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

        print("Total time taken:", total, "seconds")
        return total
    def reverse_playlist(self):
        if self.head is None or self.head.next is None:
            return

        current = self.head

        while current is not None:
            next_node = current.next

            current.next = current.prev
            current.prev = next_node

            current = next_node

        tem = self.head
        self.head = self.tail
        self.tail = tem
        