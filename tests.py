from music import Song
from singly_linked import SinglyLinkedPlaylist
from doubly_linked import DoublyLinkedPlaylist
from circular_singly_linked import CircularSinglyLinkedPlaylist
song1 = Song(1, "Tenanekegn", "Tedy Afro", "Tkur Sew", 123)
song2 = Song(2, "Jember", "Teddy Afro", "Etorica", 180)
song3 = Song(3, "chewa", "Aster", "Chewa", 200)
song4 = Song(4, "Ewedhalehu", "Aster", "Chewa", 150)

singly = SinglyLinkedPlaylist()
# Test 1: Empty playlist
assert singly.head is None
assert singly.tail is None
assert singly.size == 0

print("Test 1 passed: the playlist is empity")
# Test 2: Add a song

singly.add_song(song1)

assert singly.head.data.song_id == 1
assert singly.tail.data.song_id == 1
assert singly.size == 1

print("Test 2 passed: the song is added succesfully")
# Test 3: Adding multiple songs

singly.add_song(song2)
singly.add_song(song3)

assert singly.size == 3
assert singly.tail.data.song_id == 3

print("Test 3 passed: Add multiple songs sucesfully")
# Test 4: Reject duplicate song ID when it happens

try:
    duplicate = Song(1, "Another Song", "Artist", "Album", 100)
    singly.add_song(duplicate)
    assert False, "Duplicate ID was accepted here"
except ValueError:
    print("Test 4 passed: Duplicate ID rejected")   
# Test 5: Inserting song at position 1


singly.insert_song(1, song4)

assert singly.size == 4
assert singly.head.next.data.song_id == 4

print("Test 5 passed: Inserting song at position 1 sucesfully")
# Test 6: Removeing a song

singly.remove_song(2)

assert singly.size == 3

print("Test 6 passed: the song is removed sucesfully")
# Test 7: Searching for a song by using its name
singly.search_song("tenanekegn")
print("Test 7 passed: Searching for a song")

# Test 8: Check current playing song
singly.current_song()
print("Test 8 passed: Currently playing song")

# Test 9: Calculate total duration or time taken
assert singly.total_duration() == 473
print("Test 9 passed: Total duration or time taken")

# Test 10: Reverseing playlist
singly.reverse_playlist()

assert singly.head.data.song_id == 3
assert singly.tail.data.song_id == 1
assert singly.size == 3

print("Test 10 passed: Reverse playlist")
# Test 11: Navigate to the next song or forward Playing
singly.next_song()
print("Test 11 passed: plaing to Next song")

# Test 12: Navigating to the end
singly.next_song()
singly.next_song()
print("Test 12 passed: End boundary no songis next to here")
# DOUBLY LINKED PLAYLIST TESTS

doubly = DoublyLinkedPlaylist()

# Test 1: Add songs
doubly.add_song(song1)
doubly.add_song(song2)
doubly.add_song(song3)

assert doubly.size == 3
assert doubly.head.data.song_id == 1
assert doubly.tail.data.song_id == 3
assert doubly.head.prev is None
assert doubly.tail.next is None

print("Doubly Test 1 passed: Add songs sucesfully")

# Test 2: Forward and backward playable features
doubly.next_song()
doubly.next_song()
doubly.previous_song()

assert doubly.current.data.song_id == 2

print("Doubly Test 2 passed: Navigation")

# Test 3: Inserting and removing
doubly.insert_song(1, song4)
assert doubly.size == 4

doubly.remove_song(4)
assert doubly.size == 3

print("Doubly Test 3 passed: Insert and remove succesfully")

# Test 4: Search and duration
doubly.search_song("tenanekegn")
assert doubly.total_duration() == 503

print("Doubly Test 4 passed: Search and duration or time taken")

# Test 5: Reverseings playlist
doubly.reverse_playlist()

assert doubly.head.data.song_id == 3
assert doubly.tail.data.song_id == 1

print("Doubly Test 5 passed: Reverse")
# CIRCULAR SINGLY LINKED PLAYLIST TESTS

circular = CircularSinglyLinkedPlaylist()

# Test 1: Addng songs and check circular connection
circular.add_song(song1)
circular.add_song(song2)
circular.add_song(song3)

assert circular.size == 3
assert circular.tail.next == circular.head

print("Circular Test 1 passed: Add songs is possible and links are circular")

# Test 2: Navigation and wrapping
circular.next_song()
circular.next_song()
circular.next_song()

assert circular.current.data.song_id == 1

print("Circular Test 2 passed: Circular navigation is possible")

# Test 3: Inserting and removing
circular.insert_song(1, song4)
assert circular.size == 4

circular.remove_song(4)
assert circular.size == 3
assert circular.tail.next == circular.head

print("Circular Test 3 passed: Insert and remove succesfully")

# Test 4: Searching and duration or time taken
circular.search_song("tenanekegn")
assert circular.total_duration() == 503

print("Circular Test 4 passed: Search and duration")

# Test 5: Reversing
circular.reverse_playlist()

assert circular.head.data.song_id == 3
assert circular.tail.data.song_id == 1
assert circular.tail.next == circular.head

print("Circular Test 5 passed: Reverseing is possible")
# Test 6: Check circular traversal

count = 0
current = circular.head

while True:
    count += 1
    current = current.next

    if current == circular.head:
        break

assert count == circular.size
assert circular.tail.next == circular.head

print("Circular Test 6 passed: Traversal termination")

# Test whether empty playlists are here
s1 = SinglyLinkedPlaylist()
d1 = DoublyLinkedPlaylist()
c1 = CircularSinglyLinkedPlaylist()

assert s1.head is None and s1.tail is None and s1.current is None
assert d1.head is None and d1.tail is None and d1.current is None
assert c1.head is None and c1.tail is None and c1.current is None

print("Edge Test 1 passed: Empty playlists")


# Test single-song playlists
s1.add_song(song1)
d1.add_song(song1)
c1.add_song(song1)

assert s1.size == 1
assert d1.size == 1
assert c1.size == 1

assert s1.head == s1.tail
assert d1.head == d1.tail
assert c1.head == c1.tail

assert d1.head.prev is None
assert d1.tail.next is None
assert c1.tail.next == c1.head

print("Edge Test 2 passed: Single-song playlists cheacked")


# Test removing 1 song
s1.remove_song(1)
d1.remove_song(1)
c1.remove_song(1)

assert s1.head is None and s1.tail is None and s1.current is None
assert d1.head is None and d1.tail is None and d1.current is None
assert c1.head is None and c1.tail is None and c1.current is None

print("Edge Test 3 passed: Removing the only song")
# Edge Test 4: Reject invalid time taken or duration

try:
    Song(10, "Invalid Song", "Artist", "Album", 0)
    assert False, "Invalid duration was accepted"
except ValueError:
    print("Edge Test 4 passed: Invalid duration is not allowed here")


# Edge Test 5: Rejecting invalid insertion positions

try:
    s1.insert_song(1, song1)
    assert False, "Invalid position was accepted its impossible"
except IndexError:
    assert s1.size == 0
    print("Singly: Invalid position rejected cuz its impossible")

try:
    d1.insert_song(1, song1)
    assert False, "Invalid position was accepted succesfully"
except IndexError:
    assert d1.size == 0
    print("Doubly: Invalid position rejected cuz its impossible")

try:
    c1.insert_song(1, song1)
    assert False, "Invalid position was accepted succesfully"
except IndexError:
    assert c1.size == 0
    print("Circular: Invalid position rejected cuz its impossible")
# EDGE TEST 6: Delete head, middle and tail

def test_delete_positions(playlist):
    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)
    playlist.add_song(song4)

    playlist.remove_song(1)
    assert playlist.head.data.song_id == 2
    assert playlist.current.data.song_id == 2

    playlist.remove_song(3)
    assert playlist.head.next.data.song_id == 4

    playlist.remove_song(4)
    assert playlist.tail.data.song_id == 2
    assert playlist.size == 1


test_delete_positions(SinglyLinkedPlaylist())
test_delete_positions(DoublyLinkedPlaylist())
test_delete_positions(CircularSinglyLinkedPlaylist())

print("Edge Test 6 passed: Delete head, middle and tail")


# EDGE TEST 7: Delete currently playing tail song

def test_delete_current_tail(playlist, expected_id):
    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.next_song()
    playlist.next_song()

    playlist.remove_song(3)

    assert playlist.current.data.song_id == expected_id


test_delete_current_tail(SinglyLinkedPlaylist(), 2)
test_delete_current_tail(DoublyLinkedPlaylist(), 2)
test_delete_current_tail(CircularSinglyLinkedPlaylist(), 1)

print("Edge Test 7 passed: Current song deletion")
# Edge Test 8: Preserve currently playing song after insertion and reversal

def test_current_preserved(playlist):
    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.next_song()
    assert playlist.current.data.song_id == 2

    playlist.insert_song(1, song4)
    assert playlist.current.data.song_id == 2

    playlist.reverse_playlist()
    assert playlist.current.data.song_id == 2


test_current_preserved(SinglyLinkedPlaylist())
test_current_preserved(DoublyLinkedPlaylist())
test_current_preserved(CircularSinglyLinkedPlaylist())

print("Edge Test 8 passed: Current song preservation is possible")
# Edge Test 9: Doubly linked playable boundaries

d = DoublyLinkedPlaylist()
d.add_song(song1)
d.add_song(song2)

d.previous_song()
assert d.current.data.song_id == 1

d.next_song()
d.next_song()
assert d.current.data.song_id == 2

print("Edge Test 9 passed: Navigation boundaries or edges")
# Test 10: Duplicate IDs in  playlists

for Playlist in (SinglyLinkedPlaylist, DoublyLinkedPlaylist,
                 CircularSinglyLinkedPlaylist):

    p = Playlist()
    p.add_song(song1)

    try:
        p.add_song(Song(1, "Duplicate", "Artist", "Album", 100))
        assert False
    except ValueError:
        assert p.size == 1

print("Test 10 passed: Duplicate IDs rejected cuz its not allowed")


# Test 11: Duplicate titles and case-insensitive search

same1 = Song(20, "Same Title", "Artist A", "Album A", 100)
same2 = Song(21, "Same Title", "Artist B", "Album B", 150)

for Playlist in (SinglyLinkedPlaylist, DoublyLinkedPlaylist,
                 CircularSinglyLinkedPlaylist):

    p = Playlist()
    p.add_song(same1)
    p.add_song(same2)

    assert p.size == 2

    p.search_song("SAME TITLE")
    p.current_song()
    p.display_playlist()

print("Test 11 passed: Duplicate titles, search and display")
# Test 12: Empty playlist  and missing songs

for Playlist in (SinglyLinkedPlaylist, DoublyLinkedPlaylist,
                 CircularSinglyLinkedPlaylist):

    p = Playlist()

    p.display_playlist()
    p.current_song()
    p.next_song()
    p.search_song("Unknown Song")
    p.remove_song(999)

    assert p.total_duration() == 0

    p.add_song(song1)
    p.remove_song(999)

print("Test 12 passed: Empty operations in here and missing songs")

