from bs4 import BeautifulSoup
import requests

url = "https://www.billboard.com/charts/hot-100/2024-07-20/"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

title_list = soup.find_all('li', class_='o-chart-results-list__item')

song_titles = []
for item in title_list:
    h3 = item.find('h3', id='title-of-a-story')
    if h3:  # Only proceed if <h3> exists
        song_titles.append(h3.text.strip())
        text = f"{h3.text.strip()}\n"
        with open("../song_list.txt", "a", encoding="utf-8") as file:
            file.write(text)
print(song_titles)
