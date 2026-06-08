from albums import albums

choice = None
SONGS_LIST = 3  # constant. It is a convention
while choice != 7:
    for index, (title, artist, year, album_songs) in enumerate(albums, start=1):
        print(f"{index}. {title}")
    choice = input("Select an album (1-5) or '7' to quit: ")
    choice = 0 if choice == '' else int(choice)
    if 1 <= choice <= 5:
        print("Please select the song you want to play")
        print("---------------------------------------")
        songs = albums[choice - 1][SONGS_LIST]
        for index, (trackno, song) in enumerate(songs, start=1):
            print(f"{index}. {song}")
        song_choice = int(input("Select a song to play:"))
        song_choice = 0 if song_choice == '' else int(song_choice)
        if 1 <= song_choice <= len(songs):
            print(f"Now playing: {songs[song_choice - 1][1]}")
        else:
            print("Invalid song choice. Please try again.")
    print("-"*40)
