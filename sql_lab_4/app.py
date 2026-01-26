from flask import Flask
from controllers.song_controller import song_bp
from controllers.user_controller import user_bp
from controllers.stats_controller import stats_bp  # <--- 1. Імпорт

app = Flask(__name__)

app.register_blueprint(song_bp)
app.register_blueprint(user_bp)
app.register_blueprint(stats_bp) # <--- 2. Реєстрація

if __name__ == '__main__':
    app.run(debug=True)