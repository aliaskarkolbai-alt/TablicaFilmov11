class MovieTable:

    def __init__(self):
        self.movies_list = [
            {
                "title": "Inception",
                "genre": "Sci-Fi",
                "rating": 8.8,
                "year": 2010,
            },
            {
                "title": "Interstellar",
                "genre": "Sci-Fi",
                "rating": 8.6,
                "year": 2014,
            },
            {
                "title": "The Dark Knight",
                "genre": "Action",
                "rating": 9.0,
                "year": 2008,
            },
            {
                "title": "Pulp Fiction",
                "genre": "Crime",
                "rating": 8.9,
                "year": 1994,
            },
            {
                "title": "Spirited Away",
                "genre": "Anime",
                "rating": 8.6,
                "year": 2001,
            },
        ]

    def add_movie(self, title, genre, rating, year):
        new_movie = {
            "title": str(title),
            "genre": str(genre),
            "rating": float(rating),
            "year": int(year),
        }
        self.movies_list.append(new_movie)
        print(f" Успешно добавлено в MovieTable: '{title}' ({year})")

    def display_table(self):
        print("\n" + "=" * 55)
        print(
            f"{'Название фильма':<20} | {'Жанр':<10} | {'Рейтинг':<7} | {'Год':<5}"
        )
        print("-" * 55)
        for movie in self.movies_list:
            print(
                f"{movie['title']:<20} | {movie['genre']:<10} | {movie['rating']:<7.1f} | {movie['year']:<5}"
            )
        print("=" * 55 + "\n")

if __name__ == "__main__":
    print("--- Проверка работы класса MovieTable (Недели 1-3) ---")
    table = MovieTable()
    table.display_table()

    table.add_movie("The Matrix", "Sci-Fi", 8.7, 1999)
    table.display_table()