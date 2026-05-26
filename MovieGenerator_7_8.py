import json
from MovieFilter_4_6 import MovieFilter

class MovieGenerator(MovieFilter):

    def __init__(self):
        super().__init__()

    def genre_generator(self, genre):
        for movie in self.movies_list:
            if movie["genre"].lower() == genre.lower():
                yield movie

    def export_to_json(self, filename="movies.json"):
        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(self.movies_list, f, ensure_ascii=False, indent=4)
            print(
                f"\n Данные успешно экспортированы в JSON-файл: '{filename}'"
            )
        except Exception as e:
            print(f"Ошибка при экспорте в JSON: {e}")


if __name__ == "__main__":
    print("--- Проверка работы класса MovieGenerator (Недели 7-8) ---")

    catalog = MovieGenerator()

    print("\nВыводим фильмы жанра 'Sci-Fi' через генератор:")
    generator = catalog.genre_generator("Sci-Fi")

    for movie in generator:
        print(f" Найдено через yield: {movie['title']} ({movie['year']})")

    catalog.export_to_json("movies.json")