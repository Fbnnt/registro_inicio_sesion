from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')

class User:
    db_name = "usuarios_schema"

    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.password = data['password']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    @staticmethod
    def validate_user(datos):
        valido = True

        if len(datos['nombre']) < 2:
            flash("El nombre está muy corto", "register")
            valido = False

        if len(datos['apellido']) < 2:
            flash("El apellido está muy corto", "register")
            valido = False

        if not EMAIL_REGEX.match(datos['email']):
            flash("El email no es válido", "register")
            valido = False

        if len(datos['password']) < 8:
            flash("La contraseña debe tener 8 letras o más", "register")
            valido = False

        if datos['password'] != datos['confirm_password']:
            flash("Las contraseñas no son iguales", "register")
            valido = False

        return valido

    @classmethod
    def save(cls, datos):
        query = """
        INSERT INTO users (nombre, apellido, email, password)
        VALUES (%(nombre)s, %(apellido)s, %(email)s, %(password)s);
        """
        return connectToMySQL(cls.db_name).query_db(query, datos)

    @classmethod
    def get_by_email(cls, datos):
        query = "SELECT * FROM users WHERE email = %(email)s;"
        result = connectToMySQL(cls.db_name).query_db(query, datos)
        if not result:
            return None
        return cls(result[0])

    @classmethod
    def get_by_id(cls, datos):
        query = "SELECT * FROM users WHERE id = %(id)s;"
        result = connectToMySQL(cls.db_name).query_db(query, datos)
        if not result:
            return None
        return cls(result[0])
