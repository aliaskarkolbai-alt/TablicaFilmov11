import json
import pandas as pd
import matplotlib.pyplot as plt
from flask import Flask, jsonify, send_file

class MovieTable:
    def __init__(self):
        self.movies_list = [
            {"title": "Inception", "genre": "Sci-Fi", "rating": 8.8, "year": 2010},
            {"title": "Interstellar", "genre": "Sci-Fi", "rating": 8.6, "year": 2014},
            {"title": "The Dark Knight", "genre": "Action", "rating": 9.0, "year": 2008},
            {"title": "Pulp Fiction", "genre": "Crime", "rating": 8.9, "year": 1994},
            {"title": "Spirited Away", "genre": "Anime", "rating": 8.6, "year": 2001},
        ]

    def add_movie(self, title, genre, rating, year):
        new_movie = {
            "title": str(title),
            "genre": str(genre),
            "rating": float(rating),
            "year": int(year),
        }
        self.movies_list.append(new_movie)
        print(f"[Успех] Добавлено: '{title}'")

    def display_table(self):
        print("\n" + "=" * 55)
        print(f"{'Название фильма':<20} | {'Жанр':<10} | {'Рейтинг':<7} | {'Год':<5}")
        print("-" * 55)
        for m in self.movies_list:
            print(f"{m['title']:<20} | {m['genre']:<10} | {m['rating']:<7.1f} | {m['year']:<5}")
        print("=" * 55 + "\n")

class MovieFilter(MovieTable):
    def __init__(self):
        super().__init__()

    def filter_by_genre(self, genre):
        return [m for m in self.movies_list if m["genre"].lower() == genre.lower()]

    def sort_by_rating(self, ascending=False):
        return sorted(self.movies_list, key=lambda x: x["rating"], reverse=not ascending)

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
            print(f"[JSON] Данные экспортированы в '{filename}'")
        except Exception as e:
            print(f"Ошибка экспорта в JSON: {e}")

class MovieAnalytics(MovieGenerator):
    def __init__(self):
        super().__init__()
        self.df = None

    def load_data_to_pandas(self, json_filename="movies.json"):
        try:
            self.df = pd.read_json(json_filename)
        except Exception:
            self.export_to_json(json_filename)
            self.df = pd.DataFrame(self.movies_list)
        return self.df

    def analyze_by_genre(self):
        if self.df is None: self.load_data_to_pandas()
        print("\n--- Средний рейтинг по жанрам (groupby) ---")
        stats = self.df.groupby("genre")["rating"].mean().reset_index()
        print(stats.sort_values(by="rating", ascending=False).to_string(index=False))

    def analyze_rating_dynamics(self):
        if self.df is None: self.load_data_to_pandas()
        print("\n--- Динамика рейтингов по годам ---")
        dynamics = self.df.groupby("year")["rating"].mean().reset_index()
        print(dynamics.sort_values(by="year").to_string(index=False))

class MovieWebAPI(MovieAnalytics):
    def __init__(self):
        super().__init__()
        self.load_data_to_pandas("movies.json")
        self.app = Flask(__name__)
        self._setup_routes()

    def generate_chart(self, filename="genres_chart.png"):
        if self.df is None or self.df.empty: return None
        plt.clf()
        self.df["genre"].value_counts().plot(kind="bar", color="crimson", edgecolor="black")
        plt.title("Количество фильмов по жанрам", fontsize=14)
        plt.xlabel("Жанры", fontsize=12)
        plt.ylabel("Количество", fontsize=12)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(filename)
        print(f"[Matplotlib] График сохранен: '{filename}'")
        return filename

    def _setup_routes(self):
        @self.app.route("/api/recommend", methods=["GET"])
        def get_recommendation():
            if self.df is not None and not self.df.empty:
                top_movie = self.df.sort_values(by="rating", ascending=False).iloc[0].to_dict()
                return jsonify({"status": "success", "movie": top_movie})
            return jsonify({"status": "error"}), 404

        @self.app.route("/api/chart", methods=["GET"])
        def get_chart_file():
            chart_path = self.generate_chart()
            if chart_path:
                return send_file(chart_path, mimetype="image/png")
            return jsonify({"status": "error"}), 500

    def run_server(self, port=5000):
        print(f"\n=== ЗАПУСК СЕРВЕРА API на http://127.0.0.1:{port} ===")
        print(f"  [JSON Рекомендация] -> http://127.0.0.1:{port}/api/recommend")