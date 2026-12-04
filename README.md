
# how the music player works

## 1. about project

The Music Playlist  is a Python project that shows how linked lists can be used to control a music or song playlist.

The project implements or uses the three types of linked lists:
- Singly Linked List
- Doubly Linked List
- Circular Singly Linked List

Each implementation those lists controls a collection of songs and help them to have different playlist operations.

## 2.  the playlist Main Features

The playlist implementation of those lists include:

- Adding new songs to a playlist
- Inserting different songs at a specific position
- Removing songs from the playlist using their unique IDs
- Searching or looking for songs by title
- Displaying all songs in a playlist
- Moving to the next song or just play the songs
- Moving to the previous song  which means by using the concept of (doubly linked list)
- it can also hepl us to know the total playlist duration
- Reversing the playlist songs
- helps us to know currently selected song

## 3. what each songs contains 

Each song contains the following metadatas or informations

| Attribute |
|---|---|
| Song ID | A unique id for the song |
| Title | The name of the song |
| Artist | The artist who sing it |
| Album | describes in which album that song is exists |
| Duration | how much time itwill take |

This program checks song information. Song IDs must be valid and unique in a playlist, and the time each song takes  must be a positive integer.

## 4. DSA

### 4.1 Singly Linked List

singly linked list consists of nodes in which each node stores a song and a points to the next node.

The playlist which contains songs starts from the head or the first song and forward from one song to another in sequince. The last node or song inthis project points to `None`.

### 4.2 Doubly Linked List

doubly linked list has nodes or songs in this project which are responsible  to both the previous and next nodes or songs.

This helps the  movement in both directions in the playlist. The head or the previous song has no previous node, and the tail or the last song has no next node.

### 4.3 Circular Singly Linked List
circular singly linked list is looks like to a singly linked list, the dfference is the  last node contains back to the first node.

This leads to  a circular structure looks like loop where moving forward from our the last song or node returns back to the first song.

## 5. the Project Structure

music_player/
│
├── music.py
├── nodes.py
├── singly_linked.py
├── doubly_linked.py
├── circular_singly_linked.py
├── main.py
├── tests.py
└── README.md
```

## 6. Time Complexity

The table below here represents the common time complexities of linked-list operations.as we know the Actual complexity based on how each method is implemented in the playlist.

| Operation | Singly | Doubly | Circular Singly |
|---|---|---|---|
| Add at end | O(1)* | O(1)* | O(1)* |
| try to Search by ID | O(n) | O(n) | O(n) |
| try to search by title | O(n) | O(n) | O(n) |
| Insert at spesfic position | O(n) | O(n) | O(n) |
| Remove or delete by ID | O(n) | O(n) | O(n) |
| play playlist | O(n) | O(n) | O(n) |
| Calculate the time taken | O(n) | O(n) | O(n) |
| Reverse from back  | O(n) | O(n) | O(n) |
| paying songs in order | O(1) | O(1) | O(1) |
| turn back to the previous song | Not supported | O(1) | Not supported |

*Adding at the end is O(1) when a tail reference is maintained.

## 7. How can we Run this Project

1. fisr Install Python on your computer.
2. then Open the project folder which contains this in VS Code.
3. then Open the integrated terminal.
4. Run this following command:

```bash
python main.py
```

## 8.how can we Testing

The work of the playlist has to be be tested in different scenarios, including:

- Adding different songs
- Inser and remove songs
- Search for existing and missing songs in the playlist
- not allowed duplicate song IDs
- Handle invalid positions
- by Reverse the playlist
- Moving between different songs in the playlist
- try to Handle empty playlists
- try to handle playlists containing only one song
- Remove the currently playing song

## 9. overall or Conclusion

This project shoes how different type of linked-list can be used to organize and control a music playlist.

By using all three structures, this project helps us to understand how node connections has impact on playlist navigation, insertion, deletion, and other operations.

## 10. Author

Name: [Eden Abebaw]

Course: Data Structures and Algorithms

Language: Python
