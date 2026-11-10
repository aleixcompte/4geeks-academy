
"""
Star Wars Blog API.
Endpoints for characters, planets, users and favorites.
"""

import os
from flask import Flask, jsonify
from flask_migrate import Migrate
from flask_cors import CORS

from utils import APIException, generate_sitemap
from admin import setup_admin
from models import (
    db, User, Character, Planet,
    FavoritePlanet, FavoriteCharacter
)

app = Flask(__name__)
app.url_map.strict_slashes = False

db_url = os.getenv("DATABASE_URL")

if db_url is not None:
    app.config["SQLALCHEMY_DATABASE_URI"] = db_url.replace(
        "postgres://", "postgresql://"
    )
else:
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////tmp/test.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

MIGRATE = Migrate(app, db)
db.init_app(app)
CORS(app)
setup_admin(app)

# Test user until authentication is implemented
TEST_USER_ID = 1


@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code


# Home
@app.route("/")
def sitemap():
    return generate_sitemap(app)


# Original example endpoint
@app.route("/user", methods=["GET"])
def handle_hello():
    return jsonify({
        "msg": "Hello, this is your GET /user response "
    }), 200


# GET /people
@app.route("/people", methods=["GET"])
def get_people():
    people = db.session.execute(
        db.select(Character)
    ).scalars().all()

    return jsonify([person.serialize() for person in people]), 200


# GET /people/<id>
@app.route("/people/<int:people_id>", methods=["GET"])
def get_person(people_id):
    person = db.session.get(Character, people_id)

    if person is None:
        return jsonify({"msg": "Character not found"}), 404

    return jsonify(person.serialize()), 200


# GET /planets
@app.route("/planets", methods=["GET"])
def get_planets():
    planets = db.session.execute(
        db.select(Planet)
    ).scalars().all()

    return jsonify([planet.serialize() for planet in planets]), 200


# GET /planets/<id>
@app.route("/planets/<int:planet_id>", methods=["GET"])
def get_planet(planet_id):
    planet = db.session.get(Planet, planet_id)

    if planet is None:
        return jsonify({"msg": "Planet not found"}), 404

    return jsonify(planet.serialize()), 200


# GET /users
@app.route("/users", methods=["GET"])
def get_users():
    users = db.session.execute(
        db.select(User)
    ).scalars().all()

    return jsonify([user.serialize() for user in users]), 200


# GET /users/favorites
@app.route("/users/favorites", methods=["GET"])
def get_user_favorites():
    planets = db.session.execute(
        db.select(FavoritePlanet).filter_by(
            user_id=TEST_USER_ID
        )
    ).scalars().all()

    people = db.session.execute(
        db.select(FavoriteCharacter).filter_by(
            user_id=TEST_USER_ID
        )
    ).scalars().all()

    return jsonify({
        "planets": [item.serialize() for item in planets],
        "people": [item.serialize() for item in people]
    }), 200


# POST /favorite/planet/<id>
@app.route("/favorite/planet/<int:planet_id>", methods=["POST"])
def add_favorite_planet(planet_id):
    planet = db.session.get(Planet, planet_id)
    user = db.session.get(User, TEST_USER_ID)

    if planet is None or user is None:
        return jsonify({"msg": "User or planet not found"}), 404

    existing = db.session.execute(
        db.select(FavoritePlanet).filter_by(
            user_id=TEST_USER_ID,
            planet_id=planet_id
        )
    ).scalar_one_or_none()

    if existing is not None:
        return jsonify({"msg": "Planet already in favorites"}), 409

    favorite = FavoritePlanet(
        user_id=TEST_USER_ID,
        planet_id=planet_id
    )

    db.session.add(favorite)
    db.session.commit()

    return jsonify(favorite.serialize()), 201


# POST /favorite/people/<id>
@app.route("/favorite/people/<int:people_id>", methods=["POST"])
def add_favorite_person(people_id):
    person = db.session.get(Character, people_id)
    user = db.session.get(User, TEST_USER_ID)

    if person is None or user is None:
        return jsonify({"msg": "User or character not found"}), 404

    existing = db.session.execute(
        db.select(FavoriteCharacter).filter_by(
            user_id=TEST_USER_ID,
            character_id=people_id
        )
    ).scalar_one_or_none()

    if existing is not None:
        return jsonify({"msg": "Character already in favorites"}), 409

    favorite = FavoriteCharacter(
        user_id=TEST_USER_ID,
        character_id=people_id
    )

    db.session.add(favorite)
    db.session.commit()

    return jsonify(favorite.serialize()), 201


# DELETE /favorite/planet/<id>
@app.route("/favorite/planet/<int:planet_id>", methods=["DELETE"])
def delete_favorite_planet(planet_id):
    favorite = db.session.execute(
        db.select(FavoritePlanet).filter_by(
            user_id=TEST_USER_ID,
            planet_id=planet_id
        )
    ).scalar_one_or_none()

    if favorite is None:
        return jsonify({"msg": "Favorite planet not found"}), 404

    db.session.delete(favorite)
    db.session.commit()

    return jsonify({"msg": "Planet removed from favorites"}), 200


# DELETE /favorite/people/<id>
@app.route("/favorite/people/<int:people_id>", methods=["DELETE"])
def delete_favorite_person(people_id):
    favorite = db.session.execute(
        db.select(FavoriteCharacter).filter_by(
            user_id=TEST_USER_ID,
            character_id=people_id
        )
    ).scalar_one_or_none()

    if favorite is None:
        return jsonify({"msg": "Favorite character not found"}), 404

    db.session.delete(favorite)
    db.session.commit()

    return jsonify({"msg": "Character removed from favorites"}), 200


# Start Flask server
if __name__ == "__main__":
    PORT = int(os.environ.get("PORT", 3000))
    app.run(host="0.0.0.0", port=PORT, debug=False)
