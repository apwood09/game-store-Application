# Game Store Application

A FastAPI inventory application for browsing and managing trading cards, dice, and card sleeves. It provides server-rendered Jinja2 pages and JSON API endpoints, with SQLModel and Alembic for database access and migrations.

## Features

- Browse trading cards at `/cards`
- Browse dice at `/die`
- Browse card sleeves at `/sleeves`
- Create, update, and delete inventory items through API endpoints
- Interactive API documentation at `/docs`
- SQLite or PostgreSQL database support through `DATABASE_URL`

> Cards are currently stored in an in-memory list. Dice and sleeves use the configured SQL database.

## Tech Stack

- Python
- FastAPI
- SQLModel and SQLAlchemy
- Alembic
- Jinja2
- Pydantic
- Uvicorn
- pytest

## Project Structure

```text
game-store-Application/
├── main.py                 # FastAPI application setup
├── database.py             # Database engine and session dependency
├── models.py               # SQLModel database models
├── routers/
│   ├── cards.py            # Card pages and API routes
│   ├── dice.py             # Dice pages and API routes
│   └── sleeves.py          # Sleeve pages and API routes
├── templates/              # Jinja2 HTML templates
├── static/style.css        # Shared application styles
├── migrations/             # Alembic migration environment and revisions
├── alembic.ini             # Alembic configuration
└── requirements.txt         # Python dependencies
```

## Prerequisites

- Python 3.10 or newer
- A database supported by SQLAlchemy

## Installation

From the project directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows, activate the virtual environment with:

```powershell
.venv\Scripts\activate
```

## Configuration

Create a `.env` file in the project root and set `DATABASE_URL`.

SQLite example:

```dotenv
DATABASE_URL=sqlite:///./game_store.db
```

PostgreSQL example:

```dotenv
DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/game_store
```

Never commit `.env` or real database credentials.

## Database Setup

Start with Alembic migrations:

```bash
alembic upgrade head
```

To create a new migration after changing the models:

```bash
alembic revision --autogenerate -m "describe the change"
```

The application also calls `SQLModel.metadata.create_all(engine)` during startup.

## Running the Application

```bash
uvicorn main:app --reload
```

Open:

- Application health check: <http://127.0.0.1:8000/>
- Trading cards: <http://127.0.0.1:8000/cards>
- Dice: <http://127.0.0.1:8000/die>
- Card sleeves: <http://127.0.0.1:8000/sleeves>
- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>

## API Routes

### Root

| Method | Route | Description |
| --- | --- | --- |
| GET | `/` | Health/status response |

### Cards

| Method | Route | Description |
| --- | --- | --- |
| GET | `/cards` | Render the cards page |
| POST | `/cards` | Add a card |
| PUT | `/cards/{card_id}` | Replace a card |
| DELETE | `/cards/{card_id}` | Delete a card |

### Dice

| Method | Route | Description |
| --- | --- | --- |
| GET | `/die` | Render the dice page |
| POST | `/die` | Add a die |
| PUT | `/die/{dice_id}` | Replace a die |
| DELETE | `/die/{dice_id}` | Delete a die |

### Card Sleeves

| Method | Route | Description |
| --- | --- | --- |
| GET | `/sleeves` | Render the sleeves page |
| POST | `/sleeves` | Add sleeves |
| PUT | `/sleeves/{sleeve_id}` | Replace a sleeve record |
| DELETE | `/sleeves/{sleeve_id}` | Delete a sleeve record |

## Example Request Bodies

Card:

```json
{
  "card_id": 246,
  "name": "Bard Merefolk",
  "cost": 0.45,
  "mana_cost": "4B",
  "rarity": "common",
  "quanity": 8
}
```

Die:

```json
{
  "cost": 4.99,
  "color": "Blue",
  "category": "Polyhedral",
  "material": "Resin",
  "quanity": 10
}
```

Sleeves:

```json
{
  "cost": 7.99,
  "color": "Black",
  "finish": "Matte",
  "quanity": 20
}
```

## Testing

Run the test suite with:

```bash
pytest
```
