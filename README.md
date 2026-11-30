# Monica — Personal CRM (Documentation as Code — ЛР №11)

## Призначення та чотирирівнева піраміда документації
* **Рівень 1 (Огляд):** цей файл `README.md` та головна сторінка бази знань `docs/index.md`.
* **Рівень 2 (Developer Docs):** `docs/developer/CONTRIBUTING.md` — налаштування середовища та правила контрибуції.
* **Рівень 3 (API Docs):** `docs/api/openapi.yaml` та `docs/api/index.md` — контракт OpenAPI 3.0 та Swagger UI.
* **Рівень 4 (Architecture Docs):** `docs/architecture/sdd.md`, `isd.md` та ADR у `docs/architecture/adr/`.

## Таблиця перевірок Definition of Done (CI/CD)
| Перевірка | Інструмент / Стадія CI | Критерій проходження |
| :--- | :--- | :--- |
| API-контракт | `spectral lint docs/api/openapi.yaml` | 0 помилок (0 errors) |
| Стиль розмітки | `markdownlint` у GitHub Actions | Відсутність порушень форматування |
| Цілісність посилань | `mkdocs build --strict` | Exit Code 0 (жодного попередження) |
| Актуальність паспортів | Перевірка `review_date` у front matter | Відсутність прострочених дат без статусу `deprecated` |
