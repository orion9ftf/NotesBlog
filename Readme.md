## Blog de Notas

Un sitio donde puedes visualizar las Notas y comentarios de los usuarios.

1.- Creación de app llamada `notes_blog` la cual almacena lógica de los usuarios con sus relaciones en tablas.

2.- Crear en los modelos que mostrarán ambas tablas con sus atributos: `UserBlog` y `NotesBlog`.

3.- Una vez realizada la configuración de los modelos, se debe configurar la base de datos Postgresql con las credenciales en el archivo `settings.py -> DATABASES`

#### Considerar para la creación de usuario y sus credenciales:

Crear el usuario y contraseña en Postgresl

```sh
$ psql -U postgres

postgres=# CREATE ROLE postgresql WITH LOGIN PASSWORD 'abece1dos3';
CREATE ROLE
postgres=# CREATE DATABASE bd_notes_blog OWNER postgresql;
CREATE DATABASE
postgres=# exit
$ (venv) / python3 manage.py migrate
```

Crear super usuario para manipulación de data:
```sh
$ python3 manage.py createsuperuser

Username (leave blank to use 'ewi'): m4phyer
Email address: m4pher@email.com
Password:
Password (again):
This password is too common.
This password is entirely numeric.
Bypass password validation and create user anyway? [y/N]: y
Superuser created successfully.
```
