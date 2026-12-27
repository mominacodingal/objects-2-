class playlist:
    def __init__(self, name, genre):
        self.name = name
        self.genre = genre
        self.song = []
        print(f"Playlist {self.name} and genre {self.genre} is ready")

    def add_song(self, song):
        if song:
            self.song.append(song)
            print(f"{song} is added to the playlist")

    def remove_song(self, song):
        if song in self.song:
            self.song.remove(song)
            print(f"{song} is removed from the playlist")
        else:
            print(f"{song} is not in the playlist")

    def display(self):
        print(f"Playlist: {self.name} ({self.genre})")
        if not self.song:
            print("No songs in the playlist")
            return

        for index, song in enumerate(self.song, start=1):
            print(f"{index}. {song}")

    def __del__(self):
        print(f"Playlist {self.name} is deleted")


m1 = playlist("My Playlist", "General")
while True:
    print("\n1. Add song 2. Remove song 3. Display songs 4. Delete playlist")
    choice = input("Enter option: ").strip()

    if choice == "1":
        song = input("Enter song name: ").strip()
        m1.add_song(song)
    elif choice == "2":
        song = input("Enter song name to remove: ").strip()
        m1.remove_song(song)
    elif choice == "3":
        m1.display()
    elif choice == "4":
        del m1
        break
    else:
        print("Invalid option")                    