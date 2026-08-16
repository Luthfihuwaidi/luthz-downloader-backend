from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "app": "Luthz Downloader",
        "version": "Web 1.0",
        "status": "online"
    })


@app.route("/info", methods=["POST"])
def info():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({
            "error": "URL tidak diberikan"
        }), 400

    url = data["url"]

    try:
        options = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)

        return jsonify({
            "title": info.get("title"),
            "uploader": info.get("uploader"),
            "duration": info.get("duration"),
            "duration_string": info.get("duration_string"),
            "upload_date": info.get("upload_date"),
            "view_count": info.get("view_count"),
            "thumbnail": info.get("thumbnail")
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=10000
    )
