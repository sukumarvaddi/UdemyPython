albums = [("Welcome to my nightmare", "Alice Cooper", 1975),
          ("Bad Company", "Bad Company", 1974),
          ("Budgie", "Never Turn Your Back on a Friend", 1974),
          ("More Mayhem", "Imelda May", 2010),
          ("Metallica", "Master of Puppets", 1986)
          ]
print("_"*40)
for album in albums:
    title, artist, year = album
    print(f" Album: {title}\n Artist: {artist}\n Year: {year}")
    print("_"*40)
