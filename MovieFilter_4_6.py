from MovieTable_1_3 import MovieTable

class MovieFilter(MovieTable):

    def __init__(self):
        super().__init__()

    def filter_by_genre(self, genre):
        filtered = [
            movie
            for movie in self.movies_list
            if movie["genre"].lower() == genre.lower()
        ]
        return filtered

    def sort_by_rating(self, ascending=False):
        sorted_movies = sorted(
            self.movies_list, key=lambda x: x["rating"], reverse=not ascending
        )
        return sorted_movies

    def display_custom_list(self, custom_list, title_text="Результат"):
        print(f"\n--- {title_text} ---")
        for movie in custom_list:
            print(
                f"{movie['title']} | Жанр: {movie['genre']} | Рейтинг: {movie['rating']} | Год: {movie['year']}"
            )
        print("-" * 30)

if __name__ == "__main__":
    print("--- Проверка работы класса MovieFilter (Недели 4-6) ---")

    catalog = MovieFilter()

    sci_fi_movies = catalog.filter_by_genre("Sci-Fi")
    catalog.display_custom_list(sci_fi_movies, "Фильмы жанра Sci-Fi")

    top_movies = catalog.sort_by_rating()
    catalog.display_custom_list(top_movies, "Фильмы, отсортированные по рейтингу (Топ)")