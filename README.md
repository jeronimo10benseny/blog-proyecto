# Bitácora Django

Blog web desarrollado con Python y Django como proyecto final del curso de Python de Coderhouse.

La aplicación permite explorar publicaciones de forma pública, registrar usuarios y gestionar contenido desde una interfaz web. Cada usuario autenticado puede crear, editar y eliminar sus propias publicaciones, subir imágenes y personalizar su perfil con una biografía, un sitio web y un avatar.

El proyecto incluye autenticación, autorización por propiedad del contenido, búsqueda, mensajes temporales, validaciones, gestión de archivos multimedia y un diseño responsive desarrollado con HTML y CSS.

## Funcionalidades principales

### Publicaciones

- Listado público de publicaciones.
- Detalle individual de cada publicación.
- Creación de publicaciones desde la interfaz web.
- Edición de publicaciones propias.
- Eliminación con pantalla de confirmación.
- Carga opcional de imágenes.
- Visualización segura de posts con o sin imagen.
- Ordenación desde las publicaciones más recientes.
- Mensajes de confirmación después de crear, editar o eliminar contenido.

### Búsqueda

- Búsqueda pública mediante parámetros GET.
- Búsqueda por título.
- Búsqueda por contenido.
- Búsqueda por nombre de usuario del autor.
- Mensaje específico cuando no existen coincidencias.
- Botón para limpiar la búsqueda.

### Usuarios y autenticación

- Registro de usuarios.
- Email obligatorio y no repetido.
- Validación de nombre de usuario y contraseña.
- Inicio de sesión.
- Cierre de sesión mediante POST.
- Redirección a la página solicitada mediante el parámetro `next`.
- Cambio seguro de contraseña.
- Conservación de la sesión después del cambio de contraseña.
- Diferenciación entre visitantes anónimos y usuarios autenticados.

### Perfiles

- Perfil individual asociado a cada usuario.
- Relación uno a uno entre usuario y perfil.
- Biografía opcional.
- Sitio web personal opcional.
- Avatar opcional.
- Avatar predeterminado mediante la inicial del usuario.
- Edición segura del perfil autenticado.
- Validación del tamaño máximo del avatar.
- Estado vacío para perfiles sin biografía, sitio web o avatar.

### Autorización y seguridad

- Las publicaciones pueden consultarse sin iniciar sesión.
- Crear, editar y eliminar contenido requiere autenticación.
- Cada usuario solamente puede editar y eliminar sus propias publicaciones.
- Protección de formularios mediante CSRF.
- Contraseñas gestionadas mediante el sistema de autenticación de Django.
- Variables sensibles almacenadas fuera del código.
- `SECRET_KEY` y `DEBUG` configurados mediante variables de entorno.
- `.env`, base de datos local y archivos multimedia excluidos del repositorio.

### Experiencia de usuario

- Diseño responsive para ordenador, tablet y móvil.
- Navegación adaptada al estado de autenticación.
- Mensajes temporales de éxito y error.
- Formularios con etiquetas, textos de ayuda y errores por campo.
- Estados vacíos para publicaciones, búsquedas, temas y perfiles.
- Confirmación antes de eliminar contenido.
- Estilos propios desarrollados con CSS.
- Navegación básica accesible mediante teclado.
- Textos alternativos para imágenes.

### Temas y entradas

- Listado de temas.
- Cantidad de entradas por tema.
- Detalle de cada tema.
- Visualización de entradas asociadas.
- Gestión desde el panel administrativo de Django.

## Tecnologías utilizadas

- Python 3.12 o superior.
- Django 6.1.
- SQLite.
- Pillow.
- python-decouple.
- HTML5.
- CSS.
- Git.
- GitHub.

## Estructura principal

```text
blog-proyecto/
├── blog/
│   ├── migrations/
│   ├── static/
│   │   └── blog/
│   │       └── css/
│   │           └── styles.css
│   ├── templates/
│   │   ├── blog/
│   │   └── registration/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── config/
│   ├── settings.py
│   └── urls.py
├── .env.example
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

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

En Linux o macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

## Configuración de variables de entorno

El proyecto utiliza `python-decouple` para separar los valores sensibles del código fuente.

Creá un archivo llamado `.env` en la raíz del proyecto tomando como referencia `.env.example`.

El archivo debe tener esta estructura:

```env
SECRET_KEY=colocar-una-clave-secreta-de-django
DEBUG=True
```

Para generar una clave aleatoria de Django:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copiá el resultado y utilizalo como valor de `SECRET_KEY` dentro de `.env`.

El archivo `.env` es privado y no debe subirse al repositorio.

## Preparación de la base de datos

El repositorio no incluye la base de datos local `db.sqlite3`.

Para reconstruirla, ejecutá:

```bash
python manage.py migrate
```

Las migraciones incluidas crean:

- modelos de autenticación y sesiones de Django;
- temas y entradas;
- publicaciones;
- perfiles de usuario.

## Crear un superusuario

Para acceder al panel administrativo:

```bash
python manage.py createsuperuser
```

Si Git Bash presenta problemas con la entrada interactiva de la contraseña:

```bash
winpty python manage.py createsuperuser
```

## Ejecutar el proyecto

```bash
python manage.py runserver
```

La aplicación estará disponible en:

```text
http://127.0.0.1:8000/
```

## Rutas principales

- `/`: página de inicio.
- `/posts/`: listado y búsqueda de publicaciones.
- `/posts/nuevo/`: creación de una publicación.
- `/posts/<id>/`: detalle de una publicación.
- `/posts/<id>/editar/`: edición de una publicación propia.
- `/posts/<id>/eliminar/`: eliminación de una publicación propia.
- `/topics/`: listado de temas.
- `/registro/`: registro de usuarios.
- `/accounts/login/`: inicio de sesión.
- `/accounts/logout/`: cierre de sesión.
- `/accounts/password_change/`: cambio de contraseña.
- `/perfil/`: perfil del usuario autenticado.
- `/perfil/editar/`: edición del perfil.
- `/admin/`: panel administrativo.

## Autenticación y permisos

El listado, la búsqueda y el detalle de las publicaciones son públicos.

Para crear contenido es necesario iniciar sesión.

Cada publicación se relaciona con su autor mediante una clave foránea. Las vistas de edición y eliminación comprueban que el usuario autenticado sea el propietario del contenido.

Ocultar los botones en los templates mejora la experiencia de usuario, pero la autorización real se valida en las vistas de Django.

Los perfiles se relacionan con los usuarios mediante `OneToOneField`. La edición del perfil utiliza el usuario almacenado en la sesión, por lo que no acepta identificadores de perfiles ajenos desde la URL.

## Archivos estáticos y multimedia

Los estilos del proyecto están almacenados en:

```text
blog/static/blog/css/styles.css
```

Las imágenes subidas por los usuarios se almacenan localmente dentro de:

```text
media/posts/
media/avatars/
```

La carpeta `media/` está excluida del repositorio.

Durante el desarrollo, Django sirve estos archivos cuando `DEBUG=True`.

## Validaciones implementadas

- Título de publicación con un mínimo de tres caracteres.
- Email obligatorio.
- Email único sin distinguir mayúsculas de minúsculas.
- Validaciones de contraseña del sistema de Django.
- Biografía de hasta 500 caracteres.
- Avatar de hasta 3 MB.
- Comprobación de contenido de imagen mediante `ImageField` y Pillow.
- Formularios protegidos mediante CSRF.
- Comprobación de autoría para editar y eliminar publicaciones.

## Comprobaciones técnicas

Para revisar la configuración del proyecto:

```bash
python manage.py check
```

Para comprobar si existen cambios de modelos sin migración:

```bash
python manage.py makemigrations --check --dry-run
```

Para ver el estado de las migraciones:

```bash
python manage.py showmigrations
```

## Consideraciones para producción

Este proyecto está configurado para desarrollo y demostración local.

Antes de publicarlo como servicio de producción deberían realizarse, entre otras, las siguientes tareas:

- Configurar `DEBUG=False`.
- Definir correctamente `ALLOWED_HOSTS`.
- Utilizar HTTPS.
- Ejecutar la aplicación con un servidor WSGI o ASGI de producción.
- Configurar una base de datos apropiada para producción.
- Gestionar los archivos estáticos y multimedia mediante servicios adecuados.
- Configurar copias de seguridad, registros y monitorización.
- Ejecutar `python manage.py check --deploy` con la configuración de producción.

## Autor

**Jerónimo Diez Benseny**

Proyecto desarrollado como trabajo final y cierre del curso de Python de Coderhouse.