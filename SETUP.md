# Setup Instructions

## Prerequisites

- Python 3.12 or higher
- pip or poetry for package management

## Quick Start

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Tests

```bash
# Run all tests
pytest -v

# Run with coverage
pytest --cov=src -v

# Run specific test file
pytest tests/test_renewal_queue_service.py -v
```

### 4. Run the API

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`

### 5. Test the API

```bash
# Health check
curl http://localhost:8000/

# Queue a policy for renewal
curl -X POST http://localhost:8000/api/policy/POL-TEST-001/queue \
  -H "Content-Type: application/json" \
  -d '{"expiry_date": "2024-03-15"}'

# Check policy status (should be fast after cache warm-up)
curl http://localhost:8000/api/policy/POL-TEST-001/status

# Claim a policy as a worker
curl -X POST http://localhost:8000/api/policy/POL-TEST-001/claim \
  -H "X-Worker-Id: worker-1"

# Complete a renewal
curl -X POST http://localhost:8000/api/policy/POL-TEST-001/complete \
  -H "Content-Type: application/json" \
  -d '{"success": true, "new_policy_id": "POL-TEST-001-R"}'
```

## Project Structure

```
quandri-backend-assessment/
├── src/
│   ├── __init__.py
│   ├── main.py                          # FastAPI entry point
│   ├── services/
│   │   ├── __init__.py
│   │   └── renewal_queue_service.py     # TODO: Implement
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── policy_status.py             # TODO: Implement
│   └── repositories/
│       ├── __init__.py
│       └── carrier_integration.py       # PROVIDED - DO NOT MODIFY
├── tests/
│   ├── __init__.py
│   ├── test_renewal_queue_service.py    # TODO: Implement tests
│   └── test_policy_status_middleware.py # TODO: Implement tests
├── conftest.py
├── requirements.txt
├── pyproject.toml
├── README.md
└── SETUP.md
```

## Troubleshooting

### Import Errors

Make sure you're running from the project root directory:
```bash
cd quandri-backend-assessment
pytest -v
```

### Async Test Issues

Ensure pytest-asyncio is installed and tests are marked properly:
```python
@pytest.mark.asyncio
async def test_something():
    ...
```

## Tips

1. **Start with tests** - Implement the test cases first to understand the requirements
2. **Use asyncio.Lock** - Python's asyncio.Lock can help with concurrency control
3. **Think about caching** - A dictionary with policy_id keys can serve as a simple cache
4. **Fire-and-forget for DB writes** - Use `asyncio.create_task()` for async DB persistence
5. **Atomic claim operations** - The claim must be atomic; use locks or compare-and-swap patterns

## API Endpoints Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/api/policy/{policy_id}/queue` | Queue a policy for renewal |
| GET | `/api/policy/{policy_id}/status` | Get policy renewal status |
| POST | `/api/policy/{policy_id}/claim` | Claim a policy for processing |
| POST | `/api/policy/{policy_id}/complete` | Mark renewal as complete |
| GET | `/api/queue/pending` | Get all pending policies |
