---
owner: "@BuryakBohdan"
status: published
review_date: 2027-03-01
---
# Infrastructure Specification Document (ISD) — Monica CRM

#ops #architecture

## 1. Середовища та порядок розгортання
* Середовища: `dev` (локальний Docker), `staging` (перевірка міграцій), `production`.
* Розгортання релізу:
  1. `git fetch --tags && git checkout <release-tag>`
  2. `composer install --no-dev --optimize-autoloader`
  3. `php artisan migrate --force` (згідно з `CHANGELOG.md`)
  4. `php artisan config:cache && php artisan route:cache && php artisan queue:restart`
  5. Health-перевірка: `curl -f http://localhost/api/reminders` (очікується HTTP 200/401, не 5xx).

## 2. Відновлення після відмови та RTO/RPO
* Порядок підняття сервісів (за графом залежностей): 1) MySQL/MariaDB -> 2) Redis -> 3) PHP-FPM/Nginx -> 4) Laravel Queue Worker.
* **RTO (Recovery Time Objective):** <= 60 хвилин (15 хв виявлення + 30 хв розгортання дампу БД + 15 хв прогрів кешу і перевірка).
* **RPO (Recovery Point Objective):** <= 24 години для повних добових знімків або <= 15 хвилин при увімкненому binlog.

## 3. Політика резервного копіювання (Правило 3-2-1) та Restore Drill
* Обсяг: дамп реляційної БД MySQL (`users`, `vaults`, `contacts`, `reminders`) та `.env` конфігурації.
* Розклад та зберігання (retention): щоденні повні бекапи о 02:00 UTC (зберігаються 14 днів), щотижневі архіви (зберігаються 90 днів). Шифрування: AES-256 (`gpg --symmetric`).
* Правило 3-2-1: 3 копії даних (жива БД + локальний NVMe-снепшот + обʼєктне сховище S3), 2 різних типи носіїв (блочний диск + обʼєктне сховище), 1 копія поза основним майданчиком (інший регіон S3).
* Процедура Restore Drill (раз на квартал на staging): розшифрувати архів -> розгорнути у тестову БД `monica_restore_test` -> запустити `php artisan migrate:status` та вибірку контрольних контактів/нагадувань -> зафіксувати фактичний час відновлення в журналі.
