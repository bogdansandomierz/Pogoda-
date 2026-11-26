# Pogoda SZDW Kielce – aplikacja na Androida (Python + Kivy)

Aplikacja pobiera dane ze stacji Rzeczyca Mokra i odświeża je co 60 s.
Po zbudowaniu APK Python jest wbudowany w aplikację – na telefonie nie trzeba go instalować.

## Pliki
- `main.py` – aplikacja (Kivy)
- `buildozer.spec` – konfiguracja budowania APK
- `build-apk.yml` – automatyczne budowanie na GitHubie

## Sposób 1: GitHub Actions (najprostszy, działa z Windows)
1. Utwórz repozytorium na GitHubie i wrzuć `main.py` oraz `buildozer.spec` do głównego folderu.
2. Plik `build-apk.yml` wrzuć do folderu `.github/workflows/`.
3. Wejdź w zakładkę **Actions** → uruchom **Build APK** (pierwszy raz trwa ok. 20–40 min).
4. Pobierz APK z sekcji **Artifacts** (`pogoda-apk`).

## Sposób 2: Linux / WSL2 (Ubuntu)
```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
pip3 install --user buildozer cython
buildozer android debug
```
Gotowy plik pojawi się w `bin/*.apk`.

## Instalacja na telefonie
Skopiuj APK na telefon, otwórz go i zezwól na instalację z nieznanych źródeł.
