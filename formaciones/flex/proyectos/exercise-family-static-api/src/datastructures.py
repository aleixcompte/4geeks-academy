
"""
Estructura de datos para gestionar la familia Jackson.
"""
from random import randint


class FamilyStructure:
    def __init__(self, last_name):
        self.last_name = last_name
        self._members = []

    # Genera un identificador aleatorio.
    # No modificar este método.
    def _generateId(self):
        return randint(0, 99999999)

    # Añade un nuevo miembro a la familia.
    def add_member(self, member):
        if "id" not in member:
            member["id"] = self._generateId()

        member["last_name"] = self.last_name
        self._members.append(member)
        return member

    # Elimina un miembro por su ID.
    def delete_member(self, id):
        for member in self._members:
            if member["id"] == id:
                self._members.remove(member)
                return True
        return False

    # Busca un miembro por su ID.
    def get_member(self, id):
        for member in self._members:
            if member["id"] == id:
                return member
        return None

    # Devuelve todos los miembros.
    def get_all_members(self):
        return self._members
