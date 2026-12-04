

from music import Song
from singly_linked import SinglyLinkedPlaylist
from doubly_linked import DoublyLinkedPlaylist
from circular_singly_linked import CircularSinglyLinkedPlaylist


# Create the sample songs required by the assignment
songA = Song(1, "A", "Artist A", "Album A", 180)
songB = Song(2, "B", "Artist B", "Album B", 240)
songC = Song(3, "C", "Artist C", "Album C", 200)


# ==========================================
# 1. SINGLY LINKED PLAYLIST
# ==========================================

print("\n========== SINGLY LINKED PLAYLIST ==========")

singly = SinglyLinkedPlaylist()

singly.add_song(songA)
singly.add_song(songB)
singly.add_song(songC)

print("\nPlaylist:")
singly.display_playlist()

print("Total duration:", singly.total_duration())

print("\nForward navigation:")
singly.next_song()
singly.next_song()
singly.next_song()  # Should report the end of the playlist

print("\nCurrent song:")
singly.current_song()


# Demonstrate deletion and reversal
singly_delete = SinglyLinkedPlaylist()

singly_delete.add_song(songA)
singly_delete.add_song(songB)
singly_delete.add_song(songC)

print("\nDeleting song B:")
singly_delete.next_song()  # Select B
singly_delete.remove_song(2)

print("Current song after deletion:")
singly_delete.current_song()

print("Total after deletion:", singly_delete.total_duration())

print("\nReversing playlist:")
singly_delete.reverse_playlist()
singly_delete.display_playlist()

print("Current song after reversal:")
singly_delete.current_song()


# ==========================================
# 2. DOUBLY LINKED PLAYLIST
# ==========================================

print("\n========== DOUBLY LINKED PLAYLIST ==========")

doubly = DoublyLinkedPlaylist()

doubly.add_song(songA)
doubly.add_song(songB)
doubly.add_song(songC)

print("\nPlaylist:")
doubly.display_playlist()

print("Total duration:", doubly.total_duration())

print("\nForward and backward navigation:")
doubly.next_song()      # B
doubly.next_song()      # C
doubly.previous_song()  # Back to B

print("\nDeleting song B:")
doubly.remove_song(2)

print("Current song after deletion:")
doubly.current_song()

print("Total after deletion:", doubly.total_duration())

print("\nReversing playlist:")
doubly.reverse_playlist()
doubly.display_playlist()

print("Current song after reversal:")
doubly.current_song()


# ==========================================
# 3. CIRCULAR SINGLY LINKED PLAYLIST
# ==========================================

print("\n========== CIRCULAR SINGLY LINKED PLAYLIST ==========")

circular = CircularSinglyLinkedPlaylist()

circular.add_song(songA)
circular.add_song(songB)
circular.add_song(songC)

print("\nPlaylist:")
circular.display_playlist()

print("Total duration:", circular.total_duration())

print("\nCircular navigation:")
circular.next_song()  # B
circular.next_song()  # C
circular.next_song()  # Wraps back to A
circular.next_song()  # B

print("\nDeleting song B:")
circular.remove_song(2)

print("Current song after deletion:")
circular.current_song()

print("Total after deletion:", circular.total_duration())

print("\nReversing playlist:")
circular.reverse_playlist()
circular.display_playlist()

print("Current song after reversal:")
circular.current_song()

print("Tail points to head:", circular.tail.next == circular.head)


print("\n========== DEMONSTRATION FINISHED ==========")
