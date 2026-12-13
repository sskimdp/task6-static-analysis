# Статический анализ и тесты

- Python 3.12.16

## 1. Black

`python -m black --check --diff src tests vulture_whitelist.py`

Код возврата `0`

~~~~text
All done! ✨ 🍰 ✨
17 files would be left unchanged.

~~~~

## 2. Flake8

`python -m flake8 src --extend-ignore=CCR001`

Код возврата `0`

~~~~text
(без вывода)

~~~~

## 3. Когнитивная сложность

`python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

Код возврата `0`

~~~~text
(без вывода)

~~~~

## 4. Pyrefly

`pyrefly check --config pyrefly.toml`

Код возврата `0`

~~~~text
 INFO Checking project configured at `pyrefly.toml`
 INFO 0 errors

~~~~

## 5. Vulture

`python -m vulture src vulture_whitelist.py`

Код возврата `0`

~~~~text
(без вывода)

~~~~

## 6. Bandit

`python -m bandit -r src --baseline bandit-baseline.json`

Код возврата `0`

~~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
Run started:2026-12-13 11:14:57.780471+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 456
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 1
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 1
Files skipped (0):

~~~~

## 7. Pytest

`python -m pytest -q`

Код возврата `0`

~~~~text
........................................................................ [100%]
72 passed in 5.64s

~~~~

Итоговый код `0`
