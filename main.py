

from music import Song
from singly_linked import SinglyLinkedPlaylist
from doubly_linked import DoublyLinkedPlaylist
from circular_singly_linked import CircularSinglyLinkedPlaylist

songA = Song(1, "Tewedag", "Teddy Afro", "Etorica", 180)
songB = Song(2, "skuar", "Aster Aweke", "Tizita", 140)
songC = Song(3, "Betam new yemwedsh", "Dawit tsige", "wdua", 120)

# for singlly linked songs
print(" \nsingly LINKED PLAYLIST ")

singly = SinglyLinkedPlaylist()

singly.add_song(songA)
singly.add_song(songB)
singly.add_song(songC)

print("\nPlaylist:")
singly.display_playlist()

print("Total time taken or duration:", singly.total_duration())

print("\nForward navigation:")
singly.next_song()
singly.next_song()
singly.next_song()  

print("\nCurrent song:")
singly.current_song()

singly_delete = SinglyLinkedPlaylist()

singly_delete.add_song(songA)
singly_delete.add_song(songB)
singly_delete.add_song(songC)

print("\nDeleting or removing song B:")
singly_delete.next_song() 
singly_delete.remove_song(2)

print("Currently available song after deletion:")
singly_delete.current_song()

print("Total songs after deletion:", singly_delete.total_duration())

print("\nReversing playlist:")
singly_delete.reverse_playlist()
singly_delete.display_playlist()

print("Currently found song after reversal:")
singly_delete.current_song()

# 2. for dOUBLY LINKEd songs

print("\n DOUBLY LINKED PLAYLIST ")

doubly = DoublyLinkedPlaylist()

doubly.add_song(songA)
doubly.add_song(songB)
doubly.add_song(songC)

print("\nPlaylist:")
doubly.display_playlist()

print("Total time taken or duration:", doubly.total_duration())

print("\nForward and backward navigation:")
doubly.next_song()     
doubly.next_song()      
doubly.previous_song()  

print("\nDeleting or removing song B:")
doubly.remove_song(2)

print("Currently available song after deletion:")
doubly.current_song()

print("Total songs after deletion:", doubly.total_duration())

print("\nReverse playlist:")
doubly.reverse_playlist()
doubly.display_playlist()

print("Currently found song after reversal:")
doubly.current_song()

# for CIRCULAR sINGLY LINKEd songd

print("\nCIRCULAR SINGLY LINKED PLAYLIST ")

circular = CircularSinglyLinkedPlaylist()

circular.add_song(songA)
circular.add_song(songB)
circular.add_song(songC)

print("\nPlaylist:")
circular.display_playlist()

print("Total time taken or duration:", circular.total_duration())

print("\nCircular navigation:")
circular.next_song()  
circular.next_song()  
circular.next_song()  
circular.next_song()  

print("\nDeleting or removing song B:")
circular.remove_song(2)

print("Currently available song after deletion:")
circular.current_song()

print("Total time taken or duration after deletion:", circular.total_duration())

print("\nReversing playlist:")
circular.reverse_playlist()
circular.display_playlist()

print("Currently found song after reversal:")
circular.current_song()

print("Tail points to head which means reversed:", circular.tail.next == circular.head)


print("\ntest  Finished")
