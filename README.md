# Projekt ETL dla sklepu internetowego

Program pobiera dane z pliku CSV, API oraz bazy danych. Nastepnie je przetwarza i zapisuje wyniki w pliku csv oraz w bazie danych.

## Opis projektu

Projekt to prosty ETL dla danych e-commerce. Pobiera:
- informacje o kursach z pliku `exchange_rates.csv`
- dane sprzedazowe z `fakestoreapi`
- nazwy kategorii z tabeli `categories` w bazie danych `productcategories`

**Wynikiem jest zapis danych gotowych do analizy w bazie danych oraz raport w formacie CSV.**

## Wymagania
- Python 3.11+

## Biblioteki

pandas
requests
sqlalchemy
pyodbc
logging
sys
warnings
os

## Baza danych
Projekt korzysta z **Microsoft SQL Server**. Polaczenie z baza jest tworzone przez SQLAlchemy za pomoca sterownika **ODBC Driver 18 for SQL Server**.

## Konfiguracja

W pliku `config.py` są wszystkie najwazniejsze ustawienia. Nalezy ustawic:
- sciezke do wejsciowego pliku CSV
- sciezke do wyjsciowego pliku CSV
- sciezke do pliku z logami
- ustawienia połączenia z baza danych

## Struktura projektu

proj/
├── main.py # glowny plik, który uruchamia caly proces
├── extract_csv.py # pobiera dane z pliku CSV
├── extract_api.py # pobiera dane z API
├── extract_db.py # pobiera dane z bazy danych
├── transform_cleaning_proj2.py # łaczy dane, czyści je i liczy wyniki
├── load_proj2.py # zapisuje dane do bazy i pliku CSV
├── config.py # ustawienia projektu
├── files_in/ # dane wejsciowe
└── files_out/ # wyniki (CSV raporty)

## Jak uruchomić

1. Skonfiguruj plik `config.py`
2. Upewnij sie ze pliki są w tym samym folderze
3. Uruchom `main.py`

## Logi

Logi zapisuja sie w pliku `logs.log` ktorego sciezka jest w `config.py`. Sprawdz logi w razie blednego dzialania programu.
