# 06. Fetch API и общение фронтенда с бэкендом

## Зачем Fetch

До Fetch страница перезагружалась при каждом запросе к серверу. Fetch позволяет отправлять HTTP-запросы из JS без перезагрузки, получать данные и обновлять только нужную часть страницы.

## Fetch — основы

```js
// Базовый GET-запрос
const response = await fetch("/api/data");
const data = await response.json();
```

Fetch возвращает Promise. Нужно два `await`: первый — ждёт заголовки ответа, второй — читает тело.

## Проверка ошибок

Fetch **не бросает исключение** при 4xx/5xx — только при сетевой ошибке. Всегда проверяй `response.ok`:

```js
if (!response.ok) throw new Error(`HTTP ${response.status}`);
```

## JSON как формат обмена

Flask → JS: `jsonify(data)` возвращает JSON с заголовком `Content-Type: application/json`.  
JS → Flask: передавай заголовок `Content-Type: application/json` и читай через `request.get_json()`.

## CORS

Если фронтенд и бэкенд на разных доменах/портах — браузер блокирует запросы (CORS). При разработке обычно запускают оба с одного Flask-сервера (проблемы нет). Для раздельного деплоя: `pip install flask-cors`.

## Структура раздела

- **01_fetch_basics.html** — `fetch()`, `.then()`, `async/await`, обработка ошибок, POST с JSON-телом
- **02_flask_api.py** — REST API на Flask: `jsonify`, коды ответов, `request.get_json()`
- **03_full_example/** — полный пример: форма комментариев без перезагрузки страницы (Flask + Fetch)

## Запуск полного примера

```bash
pip install flask
python 02_flask_api.py        # API без UI
python 03_full_example/app.py # полный пример, открыть http://127.0.0.1:5000
```
