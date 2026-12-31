# aplikacja-biologi

Aplikacje do nauki biologii (zakres rozszerzony, klasa 1).

- `biologia-rozszerzona/` — główna aplikacja według podręcznika „Biologia na czasie 1”, zakres rozszerzony: 4 działy, 28 tematów, streszczenia, 405 fiszek opartych na notatkach z podręcznika (`biologia-rozszerzona/notatki/`) z powtórkami w odstępach, testy tematów (420 pytań z wyjaśnieniami, źródło: `testy/p1.txt`–`p4.txt`, wbudowuje je `testy/wbuduj_pytania.py`), obsługa klawiaturą (spacja odwraca fiszkę, 1–4 wybiera odpowiedź), plan nauki na godzinę dziennie i zakładka „Komórka” z interaktywnym schematem komórki. Treść kursu jest w tym samym pliku (`window.KURS`), bez fragmentów oznaczonych w podręczniku nożyczkami (treści niewymagane od września 2024).
- `komorka-od-srodka/` — pierwsza, prostsza aplikacja (schemat komórki, fiszki, quiz). Jej schemat jest już wbudowany w główną aplikację.

## Instalacja jako aplikacja (Windows, Android, iPhone)

Aplikacja jest aplikacją PWA: ma manifest, ikony i service worker, więc po wejściu na stronę przez GitHub Pages można ją zainstalować i działa bez internetu.
Adres: `https://hubertszumera-lang.github.io/aplikacja-biologi/` (przekierowuje do `biologia-rozszerzona/`).

- **Windows (Edge lub Chrome):** otwórz adres, kliknij ikonę „Zainstaluj” na końcu paska adresu (monitor ze strzałką) albo menu ⋯ → Aplikacje → Zainstaluj tę witrynę jako aplikację. Aplikacja pojawi się w menu Start; można ją przypiąć do paska zadań.
- **Android (Chrome):** menu ⋮ → Zainstaluj aplikację (lub Dodaj do ekranu głównego).
- **iPhone/iPad (Safari):** przycisk Udostępnij → Do ekranu początkowego.

Postęp w zainstalowanej aplikacji zapisuje się osobno od pliku otwieranego z dysku (inny adres = osobna pamięć przeglądarki).
Po zmianie plików aplikacji podbij `WERSJA` w `biologia-rozszerzona/sw.js`, żeby zainstalowane kopie pobrały nowe pliki.

## Jak pobrać i uruchomić na komputerze

Cała aplikacja to **jeden plik**: `biologia-rozszerzona/index.html` (treść kursu jest w nim w środku).

1. Na GitHubie otwórz folder `biologia-rozszerzona`, kliknij `index.html`, a potem przycisk **Download raw file** (strzałka w dół, po prawej nad kodem).
2. Zapisz plik, np. jako `Biologia.html`, gdziekolwiek chcesz (np. na pulpicie).
3. Kliknij go dwa razy — otworzy się w przeglądarce. Działa też bez internetu (wtedy z prostszą czcionką).

Postęp zapisuje się w tej przeglądarce na tym komputerze (osobno od wersji w Claude). Nie czyść danych przeglądarki dla plików lokalnych, bo postęp zniknie.

Można też pobrać całe repozytorium: **Code → Download ZIP**, rozpakować i otworzyć `biologia-rozszerzona/index.html`.
