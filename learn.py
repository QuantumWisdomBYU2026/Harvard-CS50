SHOWS = [
    "Avatar: The Last Airbender",
    "Ben 10",
    "Arthur",
    "Spongbob Squarepants",
    "Phineas and ferb",
    "Kim Possible",
    "Jimmy Neutron",
    "The Proud Family",
]

def main():
    cleaned_shows = []
    for show in SHOWS:
        cleaned_shows.append(show.strip().title())
    
    print(', '.join(cleaned_shows))

main()
s