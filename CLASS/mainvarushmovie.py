import time
import pandas as pd
from textblob import TextBlob
from colorama import init, Fore, Style

init(autoreset=True)

# 1. Load the movie database
movies = pd.read_csv("imdb_top_1000.csv")

# 2. Welcome the user
print(Fore.CYAN + Style.BRIGHT + "\n" + "=" * 42)
print(Fore.YELLOW + Style.BRIGHT + "       🎬 MOVIE MAGIC")
print(Fore.CYAN + "=" * 42)

name = input(Fore.WHITE + "\nYour name: ").strip()
genre = input(Fore.WHITE + "Choose a genre (e.g. Comedy): ").strip()
rating = float(input(Fore.WHITE + "Minimum IMDb rating (e.g. 8): "))

# 3. Analyse the user's mood
mood = input(Fore.WHITE + "Describe your mood: ").strip()
mood_score = TextBlob(mood).sentiment.polarity

if mood_score > 0:
    mood_text = "Positive 😊"
elif mood_score < 0:
    mood_text = "Negative 😞"
else:
    mood_text = "Neutral 😐"

print(Fore.MAGENTA + f"\nMood check: {mood_text} ({mood_score:.2f})")

# 4. Find movies matching the genre and rating
print(Fore.YELLOW + "\nFinding your movies", end="", flush=True)
for _ in range(3):
    print(".", end="", flush=True)
    time.sleep(0.35)

matches = movies[
    movies["Genre"].str.contains(genre, case=False, na=False)
    & (movies["IMDB_Rating"] >= rating)
]

# 5. Show up to three movie recommendations
print(Fore.CYAN + "\n\n" + "=" * 42)
print(Fore.YELLOW + Style.BRIGHT + f"   🍿 MOVIE PICKS FOR {name.upper()}")
print(Fore.CYAN + "=" * 42)

if matches.empty:
    print(Fore.RED + "No matches. Try a different genre or rating.")
else:
    picks = matches.sample(n=min(3, len(matches)))

    for number, (_, movie) in enumerate(picks.iterrows(), 1):
        score = TextBlob(str(movie["Overview"])).sentiment.polarity

        if score > 0:
            tone = "Positive 😊"
        elif score < 0:
            tone = "Negative 😞"
        else:
            tone = "Neutral 😐"

        print(Fore.GREEN + f"\n{number}. 🎥 {movie['Series_Title']}")
        print(Fore.WHITE + f"   IMDb rating: {movie['IMDB_Rating']}/10")
        print(Fore.CYAN + f"   Story tone: {tone} ({score:.2f})")

print(Fore.YELLOW + "\n✨ Enjoy your movie night!\n")
