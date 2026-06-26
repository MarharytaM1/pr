# Cats Catalog

A web application for browsing and adding cats, built with FastAPI, Jinja2 templates, and CSV-based storage.

## Tech Stack

- **Python 3.10+**
- **FastAPI** — web framework
- **Jinja2** — HTML templates
- **CSV** — data storage

## Project Structure

pr/

├── main.py        # FastAPI routes
├── models.py      # Cat model
├── db.py          # CSV database logic
├── cats.csv       # Data storage file
└── templates/     # HTML templates


## Getting Started

1. Clone the repository:
```bash
git clone https://github.com/MarharytaM1/pr.git
cd pr
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
```

3. Install dependencies:
```bash
pip install fastapi uvicorn jinja2 python-multipart
```

4. Run the server:
```bash
uvicorn main:app --reload
```

5. Open in your browser: [http://localhost:8000](http://localhost:8000)

## Routes

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Home page — list of all cats |
| GET | `/info` | Info page |
| GET | `/new` | Add a new cat form |
| POST | `/new` | Save a new cat |
| GET | `/{id}` | Individual cat page |

