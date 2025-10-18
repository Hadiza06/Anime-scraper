from bs4 import BeautifulSoup
import requests as req

def extraire_titre(url):
    response = req.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Chercher tous les éléments qui contiennent "score" dans la classe
    score_elements = soup.find_all(class_=lambda x: x and 'score' in x.lower())
    
    title_tag = soup.find('h1')
    return title_tag.text


def extraire_score(url):
    response = req.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    score_tag = soup.find('span', class_='score-label')
    return score_tag.text


# TEST
url_death_note = "https://myanimelist.net/anime/1535/Death_Note"
titre = extraire_titre(url_death_note)
print(f"\nTitre : {titre}")
score = extraire_score(url_death_note)
print(f"Score : {score}")