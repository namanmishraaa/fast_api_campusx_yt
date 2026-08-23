
# Patient Management System API

A FastAPI application for managing patient records stored in a local JSON file.

## Requirements

- Python 3.12 or newer
- [`uv`](https://docs.astral.sh/uv/)
- Git, if cloning the repository

## Setup

Clone the repository and move into the project directory:

```bash
git clone https://github.com/namanmishraaa/fast_api_campusx_yt.git
cd fast_api_campusx_yt
```

Create the virtual environment and install the project dependencies with `uv`:

```bash
uv sync
```

`uv sync` uses the Python version in `.python-version` and installs the dependencies declared in `pyproject.toml`.

## Run Locally

Start the development server from the repository root:

```bash
uv run uvicorn main:app --reload
```

The API is available at:

- http://127.0.0.1:8000
- Interactive Swagger documentation: http://127.0.0.1:8000/docs
- ReDoc documentation: http://127.0.0.1:8000/redoc

To run the server using an activated virtual environment instead:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1
uvicorn main:app --reload

# macOS/Linux
source .venv/bin/activate
uvicorn main:app --reload
```

Stop the development server with `Ctrl+C`.

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Check that the API is running |
| `GET` | `/about` | Get API information |
| `GET` | `/view` | View all patient records |
| `GET` | `/patient/{patient_id}` | View one patient record |
| `GET` | `/sort` | Sort patients by height, weight, or BMI |
| `POST` | `/create` | Create a patient record |
| `PUT` | `/edit/{patient_id}` | Update a patient record |
| `DELETE` | `/delete/{patient_id}` | Delete a patient record |

For `/sort`, provide the required `sort_by` query parameter and optionally set `order` to `asc` or `desc`. For example:

```text
http://127.0.0.1:8000/sort?sort_by=bmi&order=desc
```

## Project Structure

```text
.
├── main.py                  # FastAPI application and route definitions
├── model/patient.py         # Pydantic request models
├── utils/data_operations.py # JSON load/save helpers
├── patient.json             # Local patient data
├── pyproject.toml           # Project metadata and dependencies
└── uv.lock                  # Locked dependency versions
```

## Data Storage

Patient data is persisted in `patient.json`. Run commands from the project root so the application can resolve this relative file path correctly. Changes made through the create, update, and delete endpoints modify this local file.

## Development

There is currently no automated test suite in the repository. Use the interactive API documentation at `/docs` to exercise endpoints while developing.
