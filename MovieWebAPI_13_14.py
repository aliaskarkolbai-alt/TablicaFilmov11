import matplotlib.pyplot as plt
from flask import Flask, jsonify, send_file
from MovieAnalytics_9_12 import MovieAnalytics

class MovieWebAPI(MovieAnalytics):

    def __init__(self):
        super().__init__()
        self.load_data_to_pandas("movies.json")
        self.app = Flask(__name__)
        self._setup_routes()

    def generate_chart(self, filename="genres_chart.png"):
        if self.df is None or self.df.empty:
            print("[Ошибка] Нет данных для построения графика!")
            return None
        plt.clf()
        genre_counts = self.df["genre"].value_counts()
        genre_counts.plot(kind="bar", color="crimson", edgecolor="black")
        plt.title("Количество фильмов по жанрам", fontsize=14)
        plt.xlabel("Жанры", fontsize=12)
        plt.ylabel("Количество", fontsize=12)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(filename)
        print(f"[Matplotlib] График успешно сохранен в файл: '{filename}'")
        return filename

    def _setup_routes(self):
        @self.app.route("/api/recommend", methods=["GET"])
        def get_recommendation():
            if self.df is not None and not self.df.empty:
                top_movie = (
                    self.df.sort_values(by="rating", ascending=False)
                    .iloc[0]
                    .to_dict()
                )
                return jsonify(
                    {
                        "status": "success",
                        "message": "Рекомендация на вечер",
                        "movie": top_movie,
                    }
                )
            return jsonify({"status": "error", "message": "Данные пусты"}), 404
        @self.app.route("/api/chart", methods=["GET"])
        def get_chart_file():
            chart_path = self.generate_chart()
            if chart_path:
                return send_file(chart_path, mimetype="image/png")
            return jsonify({"status": "error", "message": "Не удалось создать график"}), 500

    def run_server(self, port=5000):
        print(f"\n=== ЗАПУСК СЕРВЕРА API на http://127.0.0.1:{port} ===")
        print("Скопируй эти ссылки и открой их в браузере:")
        print(
            f"  [JSON Рекомендация] -> http://127.0.0.1:{port}/api/recommend"
        )
        print(f"  [PNG График жанров] -> http://127.0.0.1:{port}/api/chart")
        print("===================================================\n")
        self.app.run(debug=False, port=port)

if __name__ == "__main__":
    api_server = MovieWebAPI()

    api_server.generate_chart()

    api_server.run_server(port=5000)