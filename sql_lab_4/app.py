from flask import Flask
from controllers.song_controller import song_bp

app = Flask(__name__)

# Реєструємо контролер (Blueprint)
app.register_blueprint(song_bp)

if __name__ == '__main__':
    app.run(debug=True)