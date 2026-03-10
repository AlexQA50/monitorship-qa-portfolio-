# 🧪 MonitorShop — Automated Regression Tests

Автоматизированные регрессионные тесты для интернет-магазина мониторов **MonitorShop**.

**Стек:** Python · Playwright · pytest · pytest-html · GitHub Actions

---

## 📁 Структура проекта

```
monitorship_tests/
├── conftest.py                        # Фикстуры и настройка браузера
├── pytest.ini                         # Конфигурация pytest
├── requirements.txt                   # Зависимости
├── electroshop.html                   # ← сюда положить файл сайта
│
├── tests/
│   ├── pages/                         # Page Object Model (POM)
│   │   ├── base_page.py               # Базовый POM с общими методами
│   │   ├── catalog_page.py            # Каталог: фильтры, сортировка, карточки
│   │   ├── product_page.py            # Страница товара
│   │   └── cart_page.py               # Корзина + оформление заказа
│   │
│   └── regression/                    # Регрессионные тесты
│       ├── test_header_navigation.py  # Шапка и навигация (REG-1.x)
│       ├── test_catalog_display.py    # Отображение каталога (REG-2.x)
│       ├── test_filters_sorting.py    # Фильтры и сортировка (REG-3.x)
│       ├── test_product_detail.py     # Страница товара (REG-4.x)
│       ├── test_cart.py               # Корзина (REG-5.x)
│       ├── test_checkout.py           # Оформление заказа (REG-6.x)
│       └── test_toast_notifications.py# Уведомления (REG-7.x)
│
└── .github/
    └── workflows/
        └── regression.yml             # CI/CD — GitHub Actions
```

---

## 🚀 Быстрый старт

### 1. Клонировать репозиторий

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

### 2. Положить файл сайта

Скопируй `electroshop.html` в корень проекта (рядом с `conftest.py`):

```
monitorship_tests/
└── electroshop.html   ← сюда
```

### 3. Создать виртуальное окружение

```bash
python -m venv venv

# macOS / Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

### 4. Установить зависимости

```bash
pip install -r requirements.txt
playwright install chromium
```

### 5. Запустить все регрессионные тесты

```bash
pytest tests/regression/ -v
```

---

## 🎯 Запуск по категориям

```bash
# Только тесты корзины
pytest -m cart -v

# Только тесты фильтров
pytest -m catalog -v

# Только тесты оформления заказа
pytest -m checkout -v

# Только тесты страницы товара
pytest -m product -v

# Запуск в headed-режиме (видно браузер)
pytest tests/regression/ --headed -v

# Запуск в конкретном браузере
pytest tests/regression/ --browser firefox -v
```

---

## 📊 HTML-отчёт

```bash
pytest tests/regression/ --html=reports/report.html --self-contained-html
```

Открой `reports/report.html` в браузере — увидишь полный отчёт с результатами каждого теста.

---

## ⚙️ GitHub Actions (CI/CD)

Тесты запускаются **автоматически** при каждом `push` или `pull request` в ветки `main` / `master`.

Отчёт сохраняется как **Artifact** в разделе Actions → выбери запуск → **Artifacts**.

Для ручного запуска: **Actions → Regression Tests → Run workflow**

---

## 📋 Покрытие тестами

| Раздел | Чеклист | Тестов |
|--------|---------|--------|
| REG-1 — Шапка и навигация | 1.1–1.5 | 6 |
| REG-2 — Отображение каталога | 2.1–2.6 | 8 |
| REG-3 — Фильтры и сортировка | 3.1–3.13 | 13 |
| REG-4 — Страница товара | 4.1–4.13 | 13 |
| REG-5 — Корзина | 5.1–5.11 | 9 |
| REG-6 — Оформление заказа | 6.1–6.8 | 8 |
| REG-7 — Toast-уведомления | 7.1–7.2 | 3 |
| **Итого** | | **60** |

---

## 🛠️ Технологии

| Инструмент | Версия | Назначение |
|---|---|---|
| [Playwright](https://playwright.dev/python/) | 1.49 | Браузерная автоматизация |
| [pytest](https://pytest.org) | 8.3 | Тест-раннер |
| [pytest-playwright](https://playwright.dev/python/docs/test-runners) | 0.6 | Интеграция Playwright + pytest |
| [pytest-html](https://pytest-html.readthedocs.io/) | 4.1 | HTML-отчёты |
| [GitHub Actions](https://docs.github.com/actions) | — | CI/CD |

---

## 💡 Паттерны и подходы

- **Page Object Model (POM)** — каждая страница инкапсулирует свои локаторы и действия
- **data-testid selectors** — стабильные селекторы, не зависящие от CSS
- **Фикстуры pytest** — `catalog_page`, `cart_page`, `product_page` готовы к использованию в любом тесте
- **autouse fixture** — автоматическая очистка `localStorage` перед каждым тестом
- **Маркеры pytest** — запуск по категориям (`-m cart`, `-m checkout` и т.д.)
