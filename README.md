# Blog Web con Django

Proyecto final desarrollado para el curso de Python de Coderhouse.

La aplicación consiste en un blog web donde los visitantes pueden consultar publicaciones y los usuarios registrados pueden crear, editar y eliminar sus propios posts. Las publicaciones permiten cargar una imagen opcional.

## Funcionalidades principales

- Listado público de publicaciones.
- Detalle individual de cada publicación.
- Creación de publicaciones desde la interfaz web.
- Edición y eliminación de publicaciones propias.
- Carga opcional de imágenes.
- Registro de usuarios.
- Inicio y cierre de sesión.
- Perfil básico de usuario.
- Protección de rutas mediante autenticación.
- Panel de administración de Django.
- Gestión de temas y entradas.
- Configuración mediante variables de entorno.

## Tecnologías utilizadas

- Python 3.13
- Django 6.1
- SQLite
- Pillow
- python-decouple
- HTML
- Git y GitHub

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/jeronimo10benseny/blog-proyecto.git
cd blog-proyecto
```

### 2. Crear el entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

En Git Bash para Windows:

```bash
source .venv/Scripts/activate
```

En PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 5. Configurar las variables de entorno

Crear un archivo llamado `.env` en la raíz del proyecto tomando como referencia `.env.example`.

El archivo debe contener:

```env
SECRET_KEY=colocar-una-clave-secreta-de-django
DEBUG=True
```

Para generar una clave de Django puede utilizarse:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

La clave generada debe colocarse como valor de `SECRET_KEY`.

El archivo `.env` no debe subirse al repositorio.

### 6. Aplicar las migraciones

```bash
python manage.py migrate
```

### 7. Crear un superusuario

```bash
python manage.py createsuperuser
```

Si Git Bash presenta problemas con la entrada de la contraseña:

```bash
winpty python manage.py createsuperuser
```

### 8. Iniciar el servidor

```bash
python manage.py runserver
```

La aplicación estará disponible en:

```text
http://127.0.0.1:8000/
```

## Rutas principales

- `/`: página de inicio.
- `/posts/`: listado de publicaciones.
- `/posts/nuevo/`: creación de una publicación.
- `/topics/`: listado de temas.
- `/registro/`: registro de usuarios.
- `/accounts/login/`: inicio de sesión.
- `/perfil/`: perfil del usuario autenticado.
- `/admin/`: panel administrativo.

## Autenticación y permisos

El listado y el detalle de las publicaciones son públicos.

Para crear publicaciones es necesario iniciar sesión. Cada usuario puede editar y eliminar únicamente sus propias publicaciones.

La protección se aplica desde las vistas de Django mediante `login_required` y comprobaciones de autoría.

## Base de datos y archivos multimedia

El repositorio no incluye la base de datos local `db.sqlite3` ni los archivos subidos dentro de `media/`.

La base de datos puede reconstruirse ejecutando:

```bash
python manage.py migrate
```

Las imágenes cargadas durante el uso local se almacenan dentro de `media/posts/`.

## Autor

Jerónimo Diez Benseny

Proyecto realizado como entrega final del curso de Python de Coderhouse.