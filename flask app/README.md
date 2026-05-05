# TaskAPI — Flask REST Demo

A minimal but complete Flask web application demonstrating REST API design, in-memory data, and a live web UI.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000 in your browser.

## REST Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/tasks` | List all tasks (`?completed=true/false` to filter) |
| GET | `/api/tasks/<id>` | Get a single task |
| POST | `/api/tasks` | Create a task (`{title, description?, priority?}`) |
| PATCH | `/api/tasks/<id>` | Update any task fields |
| DELETE | `/api/tasks/<id>` | Delete a task |
| GET | `/api/stats` | Aggregate stats (total, completed, by priority) |

## Example cURL calls

```bash
# List all tasks
curl http://localhost:5000/api/tasks

# Create a task
curl -X POST http://localhost:5000/api/tasks \
  -H 'Content-Type: application/json' \
  -d '{"title":"Buy milk","priority":"low"}'

# Mark complete
curl -X PATCH http://localhost:5000/api/tasks/<id> \
  -H 'Content-Type: application/json' \
  -d '{"completed":true}'

# Delete
curl -X DELETE http://localhost:5000/api/tasks/<id>

# Stats
curl http://localhost:5000/api/stats
```

## Project Structure

```
flask_app/
├── app.py              # Flask app + all API routes
├── requirements.txt
├── README.md
└── templates/
    └── index.html      # Single-page UI
```
