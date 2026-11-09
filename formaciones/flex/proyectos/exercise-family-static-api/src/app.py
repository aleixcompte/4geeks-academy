
"""
API de la familia Jackson con Flask.
"""
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from datastructures import FamilyStructure

app = Flask(__name__)
app.url_map.strict_slashes = False
CORS(app)

# Crear la familia Jackson.
jackson_family = FamilyStructure("Jackson")

# Añadir los tres miembros iniciales.
jackson_family.add_member({
    "first_name": "John",
    "age": 33,
    "lucky_numbers": [7, 13, 22]
})

jackson_family.add_member({
    "first_name": "Jane",
    "age": 35,
    "lucky_numbers": [10, 14, 3]
})

jackson_family.add_member({
    "first_name": "Jimmy",
    "age": 5,
    "lucky_numbers": [1]
})


# Obtener todos los miembros.
@app.route('/members', methods=['GET'])
def get_members():
    return jsonify(jackson_family.get_all_members()), 200


# Obtener un miembro por su ID.
@app.route('/member/<int:member_id>', methods=['GET'])
def get_member(member_id):
    member = jackson_family.get_member(member_id)

    if member is None:
        return jsonify({"error": "Member not found"}), 404

    return jsonify(member), 200


# Añadir un miembro.
@app.route('/member', methods=['POST'])
def add_member():
    member = request.get_json(silent=True)

    if not isinstance(member, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    if (
        not isinstance(member.get("first_name"), str)
        or not member["first_name"].strip()
        or type(member.get("age")) is not int
        or member["age"] <= 0
        or not isinstance(member.get("lucky_numbers"), list)
        or not all(
            type(number) is int
            for number in member["lucky_numbers"]
        )
    ):
        return jsonify({"error": "Invalid member data"}), 400

    if "id" in member:
        if (
            type(member["id"]) is not int
            or jackson_family.get_member(member["id"]) is not None
        ):
            return jsonify({"error": "Invalid member ID"}), 400

    new_member = jackson_family.add_member(member)
    return jsonify(new_member), 200


# Eliminar un miembro por su ID.
@app.route('/member/<int:member_id>', methods=['DELETE'])
def delete_member(member_id):
    deleted = jackson_family.delete_member(member_id)

    if not deleted:
        return jsonify({"error": "Member not found"}), 404

    return jsonify({"done": True}), 200


# Iniciar el servidor.
if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=True)
