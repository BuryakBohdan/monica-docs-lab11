---
owner: "@BuryakBohdan"
status: published
review_date: 2027-02-28
---
# Infrastructure Specification Document (ISD)

#ops #architecture

Звʼязки: [[sdd]], [[CONTRIBUTING]].

## Середовища та відновлення
* Середовища: dev, test/CI, production.
* Змінні: APP_ENV, APP_DEBUG, APP_URL, DB_HOST, REDIS_HOST.
* RTO: <= 2 год, RPO: <= 24 год.
