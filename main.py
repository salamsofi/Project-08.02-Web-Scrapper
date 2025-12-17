from bs4 import BeautifulSoup
import requests

response = requests.get("https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")
web_page = response.text

soup = BeautifulSoup(web_page, "html.parser")
movies = soup.find_all(name="h3", class_ = "title")

movies_list = [movie.getText() for movie in movies]
hundred_movies_list = movies_list[::-1]

print(movies_list)
print(hundred_movies_list)

hundred_movies_list[11] = "12) The Godfather Part II"

structured_list = []

for movie in hundred_movies_list:
    movie = movie.split(")")
    new_movie = movie[1]
    structured_list.append(new_movie)

with open(file="100movies.txt", mode="w", encoding="UTF-8") as file:

    for ranking, movie in enumerate(structured_list, start=1):
        file.write(f"{ranking}) {movie}\n")

print("Saved 100 movies to \'100movies.txt\'")