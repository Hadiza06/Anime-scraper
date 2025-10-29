from bs4 import BeautifulSoup
import requests as req

def extraire_titre(url):
    response = req.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    title_tag = soup.find('h1')
    return title_tag.text

def extraire_score(url):
    response = req.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    score_tag = soup.find('span', class_='score-label')
    return score_tag.text

def extraire_episodes(url):
    response = req.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    episodes_tag = soup.find('span', id='curEps')
    return episodes_tag.text

def extraire_genres(url):
    response = req.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    genre_tags = soup.find_all('span', itemprop='genre')
    genres = []
    for tag in genre_tags:
        genres.append(tag.text)
    return genres

# TEST
url_death_note = "https://myanimelist.net/anime/1535/Death_Note"
titre = extraire_titre(url_death_note)
score = extraire_score(url_death_note)
episodes = extraire_episodes(url_death_note)
genres = extraire_genres(url_death_note)

print(f"Titre : {titre}")
print(f"Score : {score}")
print(f"Épisodes : {episodes}")
print(f"Genres : {genres}")