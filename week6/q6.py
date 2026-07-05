import random


class Playlist:
    def __init__(self):
        self.songs = []

    def add_song(self, title, artist):
        self.songs.append({"title": title, "artist": artist})

    def shuffle(self):
        random.shuffle(self.songs)


playlist = Playlist()
playlist.add_song("the beaches", "edge of the earth")
playlist.add_song("whats going on", "4 non blondes")
playlist.add_song("xo", "beyonce")
playlist.add_song("everything i do", "bryan adams")
playlist.add_song("august", "taylor swift")

playlist.shuffle()

for song in playlist.songs:
    print(song["title"], "-", song["artist"])
