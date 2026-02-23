# EstateFlow CRM

База клиентов и задач для риелтора: лиды, объекты недвижимости, привязки лид–объект со статусами (просмотр, назначен, сделка), дашборд.


## Архитектура

### Слои (layered architecture)

Проект построен как «слоистый» Django-монолит:

- **Presentation layer**: `views.py`, `urls.py`, `forms.py`, `templates/**`
- **Application layer**: `services.py` (use-cases/операции над доменом)
- **Domain layer**: `models.py` (сущности + ограничения целостности)
- **Infrastructure**: `config/*`, Django ORM/миграции, admin

Правило: представления не содержат бизнес-правил — они вызывают сервисы/ORM и отдают результат в шаблоны.

### Структура

```text
estateflow-crm/
├─ manage.py                    # Точка входа Django CLI
├─ requirements.txt            # Зависимости (Django, django-environ)
├─ .env.example                # Пример переменных окружения
├─ config/                     # Настройки проекта
│  ├─ __init__.py
│  ├─ settings.py              # Конфигурация приложений, БД, шаблонов
│  ├─ urls.py                  # Корневые маршруты (admin, dashboard, leads, properties, deals)
│  ├─ asgi.py
│  └─ wsgi.py
├─ apps/
│  ├─ core/                    # Ядро: общий доменный слой
│  │  ├─ apps.py
│  │  └─ models.py             # TimestampedModel (abstract), created_at, updated_at
│  ├─ leads/                   # Лиды (кто оставил заявку)
│  │  ├─ admin.py              # Регистрация в Django Admin
│  │  ├─ apps.py
│  │  ├─ forms.py              # LeadForm для создания/редактирования
│  │  ├─ models.py             # Lead: name, phone, email, source, notes
│  │  ├─ services.py           # create_lead, update_lead (бизнес-логика)
│  │  ├─ urls.py               # /leads/, /leads/create/, /leads/<id>/...
│  │  ├─ views.py              # CRUD: List, Detail, Create, Update, Delete
│  │  └─ migrations/
│  │     └─ 0001_initial.py
│  ├─ properties/              # Объекты недвижимости (квартиры/дома)
│  │  ├─ admin.py
│  │  ├─ apps.py
│  │  ├─ forms.py              # PropertyForm
│  │  ├─ models.py             # Property, PropertyType: title, type, address, price, area_sqm, is_active
│  │  ├─ urls.py               # /properties/, /properties/create/, ...
│  │  ├─ views.py              # CRUD
│  │  └─ migrations/
│  │     └─ 0001_initial.py
│  ├─ deals/                   # Привязка лид–объект, статусы (просмотр, назначен, сделка)
│  │  ├─ admin.py
│  │  ├─ apps.py
│  │  ├─ forms.py              # DealForm (lead, property, status, notes)
│  │  ├─ models.py             # Deal, DealStatus: lead FK, property FK, status
│  │  ├─ urls.py               # /deals/, /deals/create/?lead=...&property=...
│  │  ├─ views.py              # CRUD, get_initial для предзаполнения из query
│  │  └─ migrations/
│  │     └─ 0001_initial.py
│  └─ dashboard/               # Дашборд
│     ├─ apps.py
│     ├─ urls.py               # / — главная
│     └─ views.py              # Сводка: кол-во лидов, объектов, привязок; сделки по статусам; последние записи
└─ templates/
   ├─ base.html                # Базовый шаблон, сайдбар, навигация
   ├─ dashboard/
   │  └─ index.html            # Страница дашборда
   ├─ leads/
   │  ├─ lead_list.html
   │  ├─ lead_detail.html
   │  ├─ lead_form.html
   │  └─ lead_confirm_delete.html
   ├─ properties/
   │  ├─ property_list.html
   │  ├─ property_detail.html
   │  ├─ property_form.html
   │  └─ property_confirm_delete.html
   └─ deals/
      ├─ deal_list.html
      ├─ deal_detail.html
      ├─ deal_form.html
      └─ deal_confirm_delete.html
```

- **config** — настройки проекта, корневые URL
- **apps/core** — доменный слой общего назначения: абстрактная модель `TimestampedModel` (created_at, updated_at)
- **apps/leads** — лиды (кто оставил заявку): модель, сервисы (бизнес-логика), формы, представления
- **apps/properties** — объекты (квартиры/дома): тип, адрес, цена, площадь, признак «в работе»
- **apps/deals** — привязка лида к объекту и статус: просмотр, назначен, сделка
- **apps/dashboard** — дашборд: количество лидов, объектов, объектов в работе, привязок; сделки по статусам; последние лиды, объекты, привязки

В каждом приложении: **models** (домен), **services** (при необходимости), **forms**, **views**, **urls**, **templates**, **admin**.

### Доменная модель (связи)

```text
Lead (apps.leads)
  1 ───< Deal >─── 1
Property (apps.properties)

Deal.status ∈ {view, appointment, deal}
Deal уникальна по (lead, property)
```

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate   
pip install -r requirements.txt
cp .env.example .env      
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ — дашборд. Админка: http://127.0.0.1:8000/admin/ (создайте суперпользователя: `python manage.py createsuperuser`).

## Структура запросов (маршруты)

Проект сейчас **server-rendered** (HTML), поэтому «запросы» — это HTTP GET/POST по страницам CRUD.

### Dashboard

| Method | Path | Назначение |
|---|---|---|
| GET | `/` | Дашборд (сводка: counts/последние записи) |

### Лиды (`apps.leads`)

| Method | Path | Назначение |
|---|---|---|
| GET | `/leads/` | Список лидов (пагинация) |
| GET | `/leads/create/` | Форма создания лида |
| POST | `/leads/create/` | Создание лида |
| GET | `/leads/<id>/` | Карточка лида |
| GET | `/leads/<id>/edit/` | Форма редактирования |
| POST | `/leads/<id>/edit/` | Сохранение изменений |
| GET | `/leads/<id>/delete/` | Подтверждение удаления |
| POST | `/leads/<id>/delete/` | Удаление |

### Объекты (`apps.properties`)

| Method | Path | Назначение |
|---|---|---|
| GET | `/properties/` | Список объектов (пагинация) |
| GET | `/properties/create/` | Форма создания объекта |
| POST | `/properties/create/` | Создание объекта |
| GET | `/properties/<id>/` | Карточка объекта |
| GET | `/properties/<id>/edit/` | Форма редактирования |
| POST | `/properties/<id>/edit/` | Сохранение изменений |
| GET | `/properties/<id>/delete/` | Подтверждение удаления |
| POST | `/properties/<id>/delete/` | Удаление |

### Привязки лид–объект (`apps.deals`)

| Method | Path | Назначение |
|---|---|---|
| GET | `/deals/` | Список привязок (пагинация) |
| GET | `/deals/create/` | Форма создания привязки |
| POST | `/deals/create/` | Создание привязки |
| GET | `/deals/<id>/` | Карточка привязки |
| GET | `/deals/<id>/edit/` | Форма редактирования |
| POST | `/deals/<id>/edit/` | Сохранение изменений |
| GET | `/deals/<id>/delete/` | Подтверждение удаления |
| POST | `/deals/<id>/delete/` | Удаление |

#### Query params для предзаполнения (create)

| Пример | Что делает |
|---|---|
| `/deals/create/?lead=12` | В форме создания заранее выбран лид `id=12` |
| `/deals/create/?property=7` | В форме заранее выбран объект `id=7` |
| `/deals/create/?lead=12&property=7` | Предзаполнит и лид, и объект |

### Admin

| Method | Path | Назначение |
|---|---|---|
| GET/POST | `/admin/` | Django Admin (управление всеми сущностями) |

## Основные сущности

| Сущность   | Описание |
|-----------|----------|
| **Лид**   | Имя, телефон, email, источник, заметки |
| **Объект**| Название, тип (квартира/дом), адрес, цена, площадь, в работе |
| **Привязка** | Лид + объект + статус (просмотр / назначен / сделка) + заметки |

С дашборда и карточек лида/объекта доступны переходы к спискам и к созданию привязок с предзаполненным лидом или объектом.
