from flask import request, jsonify
from data_processing import load_and_preprocess
from recommendation import recommend_content, user_preferences

def configure_routes(app):
    @app.route("/upload_preference", methods=["POST"])
    def upload_preference():
        data = request.get_json()
        user_id = data.get("userId")
        favorite_movie = data.get("favoriteMovie")

        if not user_id or not favorite_movie:
            return jsonify({"error": "Missing userId or favoriteMovie"}), 400

        user_preferences[user_id] = favorite_movie
        return jsonify({"message": "Preference saved", "userId": user_id, "favoriteMovie": favorite_movie})

    @app.route("/recommend", methods=["GET"])
    def recommend():
        n = int(request.args.get("n", 5))
        user_id = request.args.get("userId")
        title = request.args.get("title")

        if user_id:
            if user_id not in user_preferences:
                return jsonify({"error": "No preferences found for this user"}), 404
            favorite_movie = user_preferences[user_id]
            recs = recommend_content(favorite_movie, n)
            return jsonify({"userId": user_id, "favoriteMovie": favorite_movie, "recommendations": recs})

        if title:
            recs = recommend_content(title, n)
            return jsonify({"favoriteMovie": title, "recommendations": recs})

        return jsonify({"error": "Missing userId or title"}), 400
