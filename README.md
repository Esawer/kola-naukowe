# 🎓 Portal wydarzeń kół naukowych

Aplikacja webowa do przeglądania i rezerwowania miejsc na wydarzeniach kół naukowych UKEN. Projekt zaliczeniowy z przedmiotu UI.

## 📋 O projekcie

Portal zbiera w jednym miejscu informacje o kołach naukowych i organizowanych przez nie wydarzeniach (wykłady, warsztaty, konkursy, spotkania, wycieczki).

Co zawiera aplikacja:

- 🔍 lista wydarzeń z wyszukiwarką, filtrami (koło naukowe, typ wydarzenia) i sortowaniem (po dacie, po nazwie) - wszystko po stronie serwera, bez JavaScriptu
- 📅 strona szczegółów wydarzenia: termin, miejsce, prowadzący, limit miejsc, licznik zapisanych, dodatkowe informacje
- ✍️ formularz zapisu na wydarzenie z limitem miejsc i blokadą zapisu po przekroczeniu limitu lub po terminie
- 📧 wysyłka maila z potwierdzeniem zapisu
- 💬 formularz kontaktowy (na stronie głównej i w FAQ)
- 📄 podstrony informacyjne: o nas, pytania i odpowiedzi, polityka prywatności, regulamin
- 🌙 tryb ciemny z przełącznikiem, zapamiętywany w `localStorage`
- ⚙️ panel administracyjny Django do zarządzania klubami i wydarzeniami

Dane trzymane są w dwóch modelach: `Club` (koło naukowe) i `Activity` (wydarzenie), powiązanych relacją jeden do wielu (`Activity.club`).

## Dokumentacja
Pełna dokumentacja projektu znajduje się w katalogu docs: [tutaj](https://github.com/Esawer/kola-naukowe/blob/5d26eb558d530c58d20bbb8286b4bfe94d2cc5a7/docs/Ko%C5%82a%20Naukowe%20Dokumentacja.pdf)

## 🛠️ Technologie

| Technologia | Wersja | Do czego |
|---|---|---|
| Python | 3.14 | język backendu |
| Django | 6.1.3 | framework, routing, szablony, ORM, panel admina |
| SQLite | - | baza danych (`db.sqlite3`) |
| Tailwind CSS | 4.3.5 | stylowanie, budowane CLI (`@tailwindcss/cli`) |
| Resend | - | wysyłka maili |

Projekt nie jest rozbity na osobne aplikacje Django. Pakiet `config` pełni jednocześnie rolę konfiguracji projektu i aplikacji (`config/apps.py`), więc modele, widoki i szablony leżą w jednym miejscu.

## 🗺️ Podstrony

| Ścieżka | Widok | Zawartość |
|---|---|---|
| `/` | `home_view` | strona główna: lista wydarzeń, filtry, wyszukiwarka, formularz kontaktowy |
| `/o-nas/` | `about_view` | opis portalu i lista kół naukowych |
| `/pytania/` | `faq_view` | pytania i odpowiedzi, oraz formularz kontaktowy |
| `/prywatnosc/` | `privacy_view` | polityka prywatności |
| `/regulamin/` | `tos_view` | regulamin serwisu |
| `/wydarzenie/<int:id>` | `activity_view` | szczegóły wydarzenia i formularz zapisu |
| `/admin/` | - | panel administracyjny Django |

## 📁 Struktura projektu

```
/
├── manage.py                       # punkt wejścia Django
├── requirements.txt                # zależności Pythona
├── package.json                    # skrypty Tailwinda
├── db.sqlite3                      # baza SQLite
├── .env                            # sekrety, poza gitem
├── .env.example                    # wzór pliku .env
├── README.md                       # to właśnie czytasz
│
├── config/                         # projekt i aplikacja Django
│   ├── settings.py                 # konfiguracja, czytanie .env
│   ├── urls.py                     # routing
│   ├── views.py                    # widoki stron
│   ├── models.py                   # Club, Activity
│   ├── admin.py                    # rejestracja modeli w panelu
│   ├── apps.py                     # ConfigConfig
│   ├── wsgi.py / asgi.py           # wejścia serwerowe
│   │
│   ├── migrations/                 # migracje bazy
│   ├── scripts/
│   │   └── mail.py                 # wysyłka maili przez Resend
│   ├── management/commands/
│   │   └── seed_data.py            # dane demo
│   └── templates/
│       ├── config/                 # szablony stron
│       │   ├── base.html           # layout, navbar, tryb ciemny, stopka
│       │   ├── main.html           # strona główna
│       │   ├── activity.html       # szczegóły wydarzenia
│       │   ├── about.html
│       │   ├── faq.html
│       │   ├── privacy.html
│       │   └── tos.html
│       └── emails/                 # szablony maili HTML
│           ├── user_mail.html
│           └── contact_mail.html
│
└── static/
    ├── src/input.css               # źródło Tailwinda
    ├── css/output.css              # zbudowany CSS, nie edytować ręcznie
    └── images/                     # logo, favicony
```

## 🚀 Uruchomienie lokalne

Wymagania: Python 3.14 oraz Node.js z npm.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
npm install
Copy-Item .env.example .env
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_data
npm run tw:build
.\.venv\Scripts\python.exe manage.py runserver
```

Kolejne kroki:

- 📦 `pip install -r requirements.txt` - instaluje zależności Pythona z pliku `requirements.txt`
- 🎨 `npm install` - instaluje Tailwind CLI
- 📝 `Copy-Item .env.example .env` - tworzy plik konfiguracyjny na podstawie wzoru
- 🗄️ `migrate` - tworzy tabele w bazie
- 🏗️ `npm run tw:build` - buduje `static/css/output.css` z `static/src/input.css`; potrzebne tylko po zmianie klas w szablonach (`npm run tw:watch` tryb watch)
- ▶️ `runserver` - startuje serwer deweloperski

Aplikacja będzie dostępna pod `http://127.0.0.1:8000/`.

## ⚙️ Konfiguracja `.env`

Plik `.env` nie trafia do repozytorium. Wzór to `.env.example`:

| Zmienna | Opis |
|---|---|
| `DJANGO_SECRET_KEY` | klucz Django, wymagany do startu aplikacji |
| `DJANGO_DEBUG` | `1` w trybie deweloperskim, `0` na produkcji |
| `DJANGO_ALLOWED_HOSTS` | lista hostów oddzielona przecinkami |
| `RESEND_API_KEY` | klucz API Resend, bez niego nie zadziała wysyłka maili |
| `DEFAULT_FROM_EMAIL` | adres nadawcy maili (domena musi być zweryfikowana w Resend) |
| `CONTACT_EMAIL` | adres, na który trafiają wiadomości z formularza kontaktowego |

## Ikony

| Ikona | Źródło | Licencja |
|---|---|---|
| księżyc, słońce, chevron, lupa, kalendarz, kopiuj link | Heroicons (v1 i v2) | MIT |
| strzałka w górę (sortowanie po dacie) | Feather | MIT |
| Facebook, X | Simple Icons (ścieżki logotypów marek) | znaki towarowe serwisów |
| logo i favicony | wygenerowane przez AI | własne |

## 👥 Autorzy

- Igor Wróblewski
- Mateusz Węglarz
- Szymon Tworzyk
