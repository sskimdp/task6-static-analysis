# Домашнее задание 6. Статический анализ и CI

Для запуска нужны Python 3.12 и Java 17 в `PATH`. Системные тесты запускают учебный сервер из `server/` на свободном порту.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt
bash scripts/static-analysis.sh
```

Скрипт записывает вывод шести анализаторов и pytest в `static-analysis-report.md`. В GitHub Actions откройте нужный запуск. Отчёт виден в Summary, а его копию можно скачать из Artifacts под именем `static-analysis-report`.

- [Разбор замечаний и исправлений](reports/analysis.md)
- [Вывод локального прогона](reports/local-static-analysis.md)
