import pandas as pd
from MovieGenerator_7_8 import MovieGenerator

class MovieAnalytics(MovieGenerator):

    def __init__(self):
        super().__init__()
        self.df = None

    def load_data_to_pandas(self, json_filename="movies.json"):
        try:
            self.df = pd.read_json(json_filename)
            print(
                f"\n[Pandas] Данные успешно загружены из '{json_filename}' в DataFrame!"
            )
            return self.df
        except Exception as e:
            print(
                f"\n[Предупреждение] Файл {json_filename} не найден. Создаем заново..."
            )
            self.export_to_json(json_filename)
            self.df = pd.DataFrame(self.movies_list)
            return self.df

    def analyze_by_genre(self):
        if self.df is None:
            self.load_data_to_pandas()

        print("\n--- Аналитика: Средний рейтинг по жанрам (groupby) ---")
        genre_stats = self.df.groupby("genre")["rating"].mean().reset_index()
        genre_stats = genre_stats.sort_values(by="rating", ascending=False)
        print(genre_stats.to_string(index=False))
        return genre_stats

    def analyze_rating_dynamics(self):
        if self.df is None:
            self.load_data_to_pandas()

        print("\n--- Аналитика: Динамика средних рейтингов по годам ---")
        yearly_dynamics = self.df.groupby("year")["rating"].mean().reset_index()
        yearly_dynamics = yearly_dynamics.sort_values(by="year")
        print(yearly_dynamics.to_string(index=False))
        return yearly_dynamics


if __name__ == "__main__":
    print("--- Проверка работы класса MovieAnalytics (Недели 9-12) ---")
    analytics = MovieAnalytics()
    analytics.load_data_to_pandas("movies.json")
    analytics.analyze_by_genre()
    analytics.analyze_rating_dynamics()