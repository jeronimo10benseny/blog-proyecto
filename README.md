(.venv) 
Jero@Jero10Benk UCRT64 ~/OneDrive/Desktop/CODER DATA SCIENCE/PYTHON/proyecto-blog (main)
$ SECRET=$(python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
printf "SECRET_KEY=%s\nDEBUG=True\n" "$SECRET" > .env
(.venv) 
Jero@Jero10Benk UCRT64 ~/OneDrive/Desktop/CODER DATA SCIENCE/PYTHON/proyecto-blog (main)
$ test -f .env && echo ".env creado correctamente"
python manage.py check
python manage.py runserver
.env creado correctamente
System check identified no issues (0 silenced).
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
November 28, 2026 - 13:21:44
Django version 6.1.3, using settings 'config.settings'
Starting WSGI development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.1/howto/deployment/
Session data corrupted
[28/Nov/2026 13:21:59] "GET /posts/ HTTP/1.1" 200 1478
[28/Nov/2026 13:21:59] "GET /media/posts/Parlante_Jbl_Flip_7_Porttil_Azul_Original.png HTTP/1.1" 304 0
Session data corrupted
[28/Nov/2026 13:22:01] "GET /posts/ HTTP/1.1" 200 1478
(.venv) 
Jero@Jero10Benk UCRT64 ~/OneDrive/Desktop/CODER DATA SCIENCE/PYTHON/proyecto-blog (main)
$ git status -s
git status --ignored -s .env
 M config/settings.py
 M requirements.txt
?? .env.example
!! .env
(.venv) 
Jero@Jero10Benk UCRT64 ~/OneDrive/Desktop/CODER DATA SCIENCE/PYTHON/proyecto-blog (main)
$ git add config/settings.py requirements.txt .env.example
git commit -m "chore: proteger configuracion con variables de entorno"
git push origin main
git status
[main ef16318] chore: proteger configuracion con variables de entorno
 3 files changed, 8 insertions(+), 9 deletions(-)
 create mode 100644 .env.example
Enumerating objects: 10, done.
Counting objects: 100% (10/10), done.
Delta compression using up to 16 threads
Compressing objects: 100% (6/6), done.
Writing objects: 100% (6/6), 745 bytes | 745.00 KiB/s, done.
Total 6 (delta 3), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (3/3), completed with 3 local objects.
To https://github.com/jeronimo10benseny/blog-proyecto.git
   276b22e..ef16318  main -> main
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
(.venv) 
Jero@Jero10Benk UCRT64 ~/OneDrive/Desktop/CODER DATA SCIENCE/PYTHON/proyecto-blog (main)
$ 