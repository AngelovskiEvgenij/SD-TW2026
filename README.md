# Student Directory — proiect inițial

Exercițiu de aprofundare pentru cursurile 7 și 8 de Tehnologii Web, anul universitar 2026–2027.

Proiectul oferă structura inițială a aplicației Student Directory și permite obținerea listei studenților din exemplul prezentat la curs. Completați cele șase secțiuni marcate `TODO` în cod și răspunsurile din acest fișier, conform enunțului exercițiului și materialelor de curs.

## Instalare și pornire

Utilizați Python 3.10 sau o versiune ulterioară compatibilă cu Django 5.2. Verificați versiunea instalată prin comanda `python3 --version` pe macOS/Linux sau `py --version` pe Windows.

Dezarhivați fișierul `student-directory-starter.zip` și deschideți un terminal în directorul care conține folderul extras. Executați comenzile corespunzătoare sistemului de operare. Dacă terminalul este deja deschis în folderul `student-directory-starter`, omiteți comanda `cd student-directory-starter`.

macOS / Linux:

```sh
cd student-directory-starter
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py test students
python manage.py runserver
```

Windows PowerShell:

```powershell
cd student-directory-starter
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py test students
python manage.py runserver
```

Dacă activarea mediului virtual este blocată în PowerShell, omiteți comanda de activare și utilizați `.\.venv\Scripts\python.exe` în loc de `python` în comenzile ulterioare.

După pornirea serverului, deschideți <http://127.0.0.1:8000/api/students/>. Răspunsul trebuie să conțină lista celor doi studenți, în format JSON. Opriți serverul cu Ctrl+C.

Ruta `/` nu este definită în proiect; accesarea adresei <http://127.0.0.1:8000/> returnează codul HTTP 404.

Datele despre studenți sunt fictive și sunt păstrate în lista Python `STUDENTS`. Comanda `migrate` creează tabelele standard Django în baza SQLite. Datele din `STUDENTS` nu sunt salvate în această bază.

Configurația proiectului și valoarea demonstrativă a parametrului `SECRET_KEY` sunt destinate exclusiv rulării locale.

## Structura proiectului

```text
student-directory-starter/
├── manage.py
├── requirements.txt
├── README.md
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── students/
    ├── __init__.py
    ├── apps.py
    ├── admin.py
    ├── models.py
    ├── migrations/__init__.py
    ├── urls.py
    ├── views.py
    └── tests.py
```

## E1 — Analiza structurii proiectului

Explicați pe scurt, cu propriile cuvinte, rolul fiecărui fișier:

| Fișier | Rol |
| --- | --- |
| `config/settings.py` | Conține configurația globală a proiectului Django: aplicațiile instalate (`INSTALLED_APPS`), middleware, fișierul principal de rute (`ROOT_URLCONF`), baza de date SQLite, fusul orar, limba și setările de securitate/dezvoltare (`DEBUG`, `ALLOWED_HOSTS`). |
| `config/urls.py` | Definește tabela principală de rutare a proiectului. Mapează ruta `admin/` către panoul de administrare Django și deleagă toate cererile cu prefixul `api/` către fișierul `students/urls.py` prin `include()`. |
| `students/urls.py` | Definește rutele specifice aplicației `students` (relative la prefixul `/api/`), asociind fiecare endpoint (`students/`, `students/<int:student_id>/`, `health/`) cu funcția corespunzătoare din `students/views.py`. |
| `students/views.py` | Conține logica de tratare a cererilor HTTP (funcțiile view: `student_list`, `student_detail`, `health`) și datele în memorie (`STUDENTS`), care va genera răspunsuri JSON cu codurile de stare HTTP adecvate. |
| `students/tests.py` | Conține testele automate (bazate pe `django.test.TestCase` și Django Test Client) care verifică funcționarea endpoint-urilor, codurile HTTP returnate și structura răspunsurilor JSON. |

Descrieți traseul unei cereri HTTP, de la primirea acesteia de către aplicația Django până la generarea răspunsului:

1. Clientul (browser, `curl` sau Test Client) trimite o cerere HTTP (de exemplu, `GET /api/students/2/`) către serverul web Django (prin interfața WSGI/ASGI).
2. Django creează un obiect `HttpRequest` care conține metoda HTTP, calea URL, antetele și eventualii parametri.
3. Cererea trece în ordine prin lista de componente `MIDDLEWARE` definite în `config/settings.py` (securitate, sesiuni, CSRF, autentificare etc.).
4. Django consultă modulul de rutare principal (`ROOT_URLCONF = "config.urls"`), potrivește prefixul `api/` și redirecționează restul căii (`students/2/`) către `students/urls.py`.
5. În `students/urls.py`, Django potrivește tiparul `students/<int:student_id>/`, extrage parametrul întreg `student_id = 2` și apelează funcția asociată `views.student_detail(request, student_id=2)`.
6. Decoratorul `@require_GET` verifică metoda HTTP (returnând `405 Method Not Allowed` dacă nu este `GET`), apoi funcția view caută studentul în lista `STUDENTS` și returnează un obiect `JsonResponse` (cu status `200` sau `404`).
7. Răspunsul trece înapoi prin `MIDDLEWARE` în ordine inversă și este trimis către client sub formă de răspuns HTTP cu antetele și corpul JSON corespunzătoare.

## E2 — Completarea serviciului REST

Completați secțiunile marcate `TODO 1`–`TODO 5` în fișierele `students/views.py` și `students/urls.py`:

| Marcaj | Fișier | Sarcină | Cerință |
| --- | --- | --- | --- |
| `TODO 1` | `students/views.py` | Permiteți numai cereri GET pentru lista studenților, folosind decoratorul `require_GET`. | E2.c |
| `TODO 2` | `students/views.py` | Returnați datele studentului solicitat în format JSON, cu codul HTTP 200, sau un răspuns 404 dacă studentul nu există. Utilizați lista `STUDENTS`. | E2.a |
| `TODO 3` | `students/views.py` | Implementați verificarea stării serviciului: codul HTTP 200 și răspunsul JSON `{"status": "ok"}`. | E2.b |
| `TODO 4` | `students/urls.py` | Adăugați ruta pentru obținerea datelor unui student pe baza identificatorului său. | E2.d |
| `TODO 5` | `students/urls.py` | Adăugați ruta pentru verificarea stării serviciului, accesibilă la `/api/health/`. | E2.d |

În proiectul inițial, funcțiile `student_detail` și `health` returnează provizoriu codul HTTP 501. Rutele corespunzătoare nu sunt încă definite, astfel încât cererile către aceste adrese primesc răspunsul 404. Înlocuiți răspunsurile provizorii și adăugați rutele conform cerințelor.

## E3 — Testarea serviciului REST

### Verificarea răspunsurilor HTTP

Verificați cele cinci cereri din tabel. Coloana a doua descrie comportamentul proiectului inițial, iar coloana a treia indică rezultatele cerute după completarea exercițiului.

| Cerere | În proiectul inițial | După completarea exercițiului |
| --- | --- | --- |
| GET `/api/students/` | 200, lista celor doi studenți | 200, lista studenților |
| GET `/api/students/2/` | 404, rută nedefinită | 200, datele studentului Radu Ionescu |
| GET `/api/students/999/` | 404, rută nedefinită | 404, student inexistent |
| GET `/api/health/` | 404, rută nedefinită | 200, `{"status": "ok"}` |
| POST `/api/students/` prin Django Test Client | 200, metoda nu este încă restricționată | 405, metodă nepermisă |

Mențineți serverul pornit în primul terminal. Dacă l-ați oprit, porniți-l din nou prin comanda `python manage.py runserver`, din folderul proiectului, cu mediul virtual activat. Deschideți un al doilea terminal și executați următoarele comenzi pentru cererile GET:

```sh
curl -i http://127.0.0.1:8000/api/students/
curl -i http://127.0.0.1:8000/api/students/2/
curl -i http://127.0.0.1:8000/api/students/999/
curl -i http://127.0.0.1:8000/api/health/
```

Pe Windows, utilizați `curl.exe` în loc de `curl`.

Pentru verificarea cererii POST, accesați folderul `student-directory-starter` în al doilea terminal și activați mediul virtual:

macOS / Linux:

```sh
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Apoi deschideți consola Django:

```sh
python manage.py shell
```

Executați în consolă:

```python
from django.test import Client, override_settings

with override_settings(ALLOWED_HOSTS=["testserver"]):
    response = Client().post("/api/students/")
    print(response.status_code)
```

În consola interactivă standard, apăsați Enter pe o linie goală pentru a executa blocul. După aplicarea decoratorului `require_GET`, rezultatul trebuie să fie 405. Închideți consola prin comanda `exit()`.

Django Test Client nu verifică implicit protecția CSRF. O cerere POST trimisă prin curl poate primi codul 403 din cauza acestei protecții, înainte de executarea funcției care tratează cererea.

### Testul automat

În `students/tests.py`, completați secțiunea `TODO 6` prin adăugarea unui test pentru `/api/health/`. Testul trebuie să verifice atât codul HTTP 200, cât și conținutul JSON `{"status": "ok"}`.

Din folderul proiectului, cu mediul virtual activat, executați:

```sh
python manage.py test students
```

Proiectul inițial conține un singur test, pentru lista studenților. Acest test este deja implementat; executarea sa cu succes nu confirmă îndeplinirea celorlalte cerințe.

### Rezultatele verificărilor

Versiunile Python și Django utilizate: *Python 3.12.16*; *Django 5.2.20*

Rezultatul executării testelor automate: 
```text
*Found 5 test(s).
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
.....
----------------------------------------------------------------------
Ran 5 tests in 0.003s

OK
Destroying test database for alias 'default'...*
```

Dovezi pentru cele cinci cereri din tabel:
```text
(.venv) evgenijangelovski@Evgenijs-MacBook-Air student-directory-starter % curl -i http://127.0.0.1:8000/api/students/
HTTP/1.1 200 OK
Date: Wed, 02 Dec 2026 21:09:50 GMT
Server: WSGIServer/0.2 CPython/3.12.16
Content-Type: application/json
X-Frame-Options: DENY
Content-Length: 102
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin

{"items": [{"id": 1, "name": "Ana Popescu", "year": 3}, {"id": 2, "name": "Radu Ionescu", "year": 3}]}(.venv) evgenijangelovski@Evgenijs-MacBook-Air student-directory-starter % curl -i http://127.0.0.1:8000/api/students/2/
HTTP/1.1 200 OK
Date: Wed, 02 Dec 2026 21:09:54 GMT
Server: WSGIServer/0.2 CPython/3.12.16
Content-Type: application/json
X-Frame-Options: DENY
Content-Length: 44
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin

{"id": 2, "name": "Radu Ionescu", "year": 3}%                                                         (.venv) evgenijangelovski@Evgenijs-MacBook-Air student-directory-starter % curl -i http://127.0.0.1:8000/api/students/999/
HTTP/1.1 404 Not Found
Date: Wed, 02 Dec 2026 21:09:58 GMT
Server: WSGIServer/0.2 CPython/3.12.16
Content-Type: application/json
X-Frame-Options: DENY
Content-Length: 31
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin

{"detail": "Student not found"}%                                                                      (.venv) evgenijangelovski@Evgenijs-MacBook-Air student-directory-starter % curl -i http://127.0.0.1:8000/api/health/
HTTP/1.1 200 OK
Date: Wed, 02 Dec 2026 21:10:01 GMT
Server: WSGIServer/0.2 CPython/3.12.16
Content-Type: application/json
X-Frame-Options: DENY
Content-Length: 16
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin

{"status": "ok"}%

(.venv) evgenijangelovski@Evgenijs-MacBook-Air student-directory-starter % python manage.py shell -c 'from django.test import Client, override_settings; print("POST /api/students/ ->", override_settings(ALLOWED_HOSTS=["testserver"])(lambda: Client().post("/api/students/").status_code)())'
6 objects imported automatically (use -v 2 for details).

Method Not Allowed (POST): /api/students/
POST /api/students/ -> 405
```

## E4 — Explicarea soluției

1. De ce este utilizată metoda HTTP GET pentru obținerea informațiilor despre studenți?

   *În arhitectura REST, metoda `GET` este destinată exclusiv citirii resurselor, fără a modifica starea serverului. Este o metodă sigură și idempotentă (apelată repetat, produce același efect și nu alterează datele), ceea ce o face potrivită pentru interogarea listei de studenți sau a detaliilor unui student.*

2. Care este diferența dintre `HttpResponse` și `JsonResponse` în Django?

   *`HttpResponse` este clasa de bază pentru răspunsuri HTTP și trimite conținut generic (implicit cu `Content-Type: text/html`), care necesită serializarea manuală a datelor dacă vrem JSON. `JsonResponse` este o subclasă a `HttpResponse` specializată pentru API-uri, adică serializează automat dicționarele/structurile Python în format JSON și setează implicit antetul `Content-Type: application/json`.*

3. Cum identifică Django funcția care trebuie executată pentru un anumit URL?

   *Django pornește de la modulul configurat în `ROOT_URLCONF` (`config/urls.py`) și parcurge secvențial lista `urlpatterns`. La prima potrivire, ori apelează direct funcția view asociată, ori delegă restul căii către un alt fișier de rute prin `include()` (cum face `api/` către `students/urls.py`). Dacă tiparul conține convertoare de cale (ex. `<int:student_id>`), Django validează tipul valorii și o transmite ca argument funcției view. Dacă nu se găsește nicio potrivire, returnează `404 Not Found`.*

4. De ce este potrivit codul HTTP 404 atunci când studentul solicitat nu există?

   *Codul `404 Not Found` indică standard faptul că serverul a înțeles cererea, dar resursa identificată prin URI-ul cerut (de exemplu `/api/students/999/`) nu există. Astfel, clientul API poate distinge clar între o resursă inexistentă (`404`), o cerere validă cu date găsite (`200`) și o eroare internă a serverului (`500`).*

## Declararea utilizării instrumentelor de inteligență artificială

Dacă ați folosit instrumente de inteligență artificială, precizați care au fost acestea, pentru ce le-ați folosit și cum ați verificat rezultatele, conform fișei disciplinei. Dacă nu ați folosit astfel de instrumente, menționați acest lucru.

*Pentru realizarea acestui exercițiu, am utilizat Gemini ca asistent de clarificare a cerințelor unde era nevoia, verificare a implementării funcțiilor din `students/views.py`, `students/urls.py` și `students/tests.py`.*

## Predare

Includeți în arhiva cu rezolvarea individuală codul sursă, fișierul `README.md` cu răspunsurile și rezultatele verificărilor, testele și `requirements.txt`.

Înainte de arhivare, excludeți directoarele `.venv` și `__pycache__`, baza locală `db.sqlite3` și fișierele temporare. Nu includeți parole, token-uri sau chei API.
