from bs4 import BeautifulSoup
import requests as req




def extraire_titre(url):
    response = req.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    #print(soup.prettify()[:500])
    title_tag = soup.find('h1')
    return title_tag.text






url_death_note = "https://myanimelist.net/anime/1535/Death_Note"
titre = extraire_titre(url_death_note)
print(f"Titre : {titre}")



#print(response.text[:500])