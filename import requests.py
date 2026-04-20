import requests
from bs4 import BeautifulSoup
from random import choice
from time import sleep

all_dialogues = []

base_url = "http://quotes.toscrape.com"
url = "/page/1"

while url:
    res = requests.get(f"{base_url}{url}")
    print(f"Scraping {base_url}{url}")
    
    soup = BeautifulSoup(res.text, "html.parser")
    
    quotes = soup.find_all(class_="quote")
    
    for quote in quotes:
        all_dialogues.append({
            "dialogue": quote.find(class_="text").get_text(),
            "movie": quote.find(class_="author").get_text(),  # treating author as movie
            "link": quote.find("a")["href"]
        })
    
    next_btn = soup.find(class_="next")
    url = next_btn.find("a")["href"] if next_btn else None
    
    sleep(2)

# pick random dialogue
dialogue = choice(all_dialogues)

remaining_guesses = 4

print("\n🎬 Guess the movie from this dialogue:\n")
print(dialogue["dialogue"])

guess = ""

while guess.lower() != dialogue["movie"].lower() and remaining_guesses > 0:
    guess = input(f"\nYour guess (Movie Name): ")
    
    if guess.lower() == dialogue["movie"].lower():
        print("🎉 Correct! You got it!")
        break
    
    remaining_guesses -= 1
    
    if remaining_guesses == 3:
        res = requests.get(f"{base_url}{dialogue['link']}")
        soup = BeautifulSoup(res.text, "html.parser")
        
        birth_date = soup.find(class_="author-born-date").get_text()
        print(f"💡 Hint: Released around: {birth_date} (fake hint style)")
    
    elif remaining_guesses == 2:
        print(f"💡 Hint: First letter of movie: {dialogue['movie'][0]}")
    
    elif remaining_guesses == 1:
        print(f"💡 Hint: Movie name length: {len(dialogue['movie'])}")
    
    else:
        print(f"❌ Out of guesses! Answer was: {dialogue['movie']}")