# Star Wars Blog API

API REST desarrollada con Python, Flask y SQLAlchemy.

Permite consultar usuarios, personajes y planetas, ademas de agregar y eliminar favoritos.

## Ejecucion

Configurar las variables de entorno y PostgreSQL.

Instalar dependencias: pipenv install

Aplicar migraciones: pipenv run upgrade

Iniciar servidor: pipenv run start

## Comprobaciones

Diez endpoints registrados en Flask. Pruebas de consulta y gestion de favoritos superadas en el entorno de desarrollo.

Nota: se utiliza provisionalmente el usuario con ID 1 porque no hay autenticacion.
