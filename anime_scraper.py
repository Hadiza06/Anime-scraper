import requests as req



url = "https://myanimelist.net/anime/1535/Death_Note"

response = req.get(url)

print(response.text[:500])
print(response.status_code)