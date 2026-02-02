# Technical Assessment: Senior Backend Developer (Python/FastAPI)

**Project:** The Policy Renewal Automation Engine  
**Role:** Senior Backend Developer  
**Tech Stack:** Python 3.12, FastAPI, pytest  
**Focus:** Concurrency, Caching, Background Jobs, Queue Processing, System Design

---

## Getting Started

Clone this repository:
```bash
git clone [REPO_URL]
cd quandri-backend-assessment
```

See `SETUP.md` for detailed setup instructions.

---

## 1. Scenario & Context

You are a Senior Backend Engineer at Quandri. We're building automation tools for insurance brokerages to streamline policy renewals. Our platform identifies policies approaching expiration and queues them for automated renewal processing.

**The Problem:** We integrate with legacy insurance carrier systems that have slow response times (~100ms latency). When a policy is queued for renewal, we must:
1. Ensure each policy is processed **exactly once** (no duplicate renewals)
2. Handle **concurrent processing** where multiple workers might try to claim the same policy
3. Provide **fast API responses** (<20ms) while background jobs handle the slow carrier calls

**The "Ask" from the Product Team:**
> "Build a robust policy renewal queue system. Policies approaching expiration should be added to a processing queue. When a worker picks up a policy, it must be marked as 'processing' atomically — no two workers should ever process the same policy. We need a status check middleware that returns policy renewal status quickly (<20ms) even though the carrier systems are slow. Background jobs will handle the actual carrier communication."

---

## 2. Technical Requirements

### A. The Renewal Queue Service (Core Logic)
Create a `RenewalQueueService` that manages the policy renewal queue.
- Add policies to the renewal queue
- Claim a policy for processing (atomic operation — only one worker succeeds)
- Mark policies as completed or failed
- Get policy renewal status quickly (cached)

### B. The Concurrency Challenge (Duplicate Prevention)
**Scenario:** A policy (POL-12345) is in the queue. Three workers simultaneously try to claim it for processing.

**Requirement:** Only ONE worker must successfully claim the policy. The other two must receive a "policy already claimed" response.

**Constraint:** You cannot rely solely on the database for this check due to latency. You must implement a strategy to handle this atomically (e.g., locking, atomic operations, or optimistic concurrency).

### C. The Status Middleware (20ms Requirement)
Create a FastAPI middleware that:
- Intercepts requests to `/api/policy/{policy_id}/status`
- Returns cached policy renewal status in <20ms
- Falls back to database only on cache miss

### D. Background Job Simulation
The provided `CarrierIntegrationRepository` simulates slow carrier API calls (~100ms). Your service must:
- Queue policies for processing
- Process them asynchronously (fire-and-forget for DB persistence)
- Update status when complete

### E. Testing (Critical)
You must implement comprehensive unit tests:
- **Test 1:** `test_claim_policy_returns_false_when_already_claimed`
- **Test 2:** `test_concurrent_claims_only_one_succeeds` (3 concurrent claims on same policy = 1 success, 2 failures)
- **Test 3:** `test_status_response_under_20ms` (verify caching works)

---

## 3. Project Structure

```
quandri-backend-assessment/
├── src/
│   ├── __init__.py
│   ├── main.py                          # FastAPI app entry point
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

---

## 4. What You Need to Implement

### RenewalQueueService (`src/services/renewal_queue_service.py`)
**Status:** Currently raises `NotImplementedError`

**Task:** Implement the core queue management methods

**Methods to implement:**
- `queue_policy(policy_id: str, expiry_date: str) -> bool` — Add policy to queue
- `claim_policy(policy_id: str, worker_id: str) -> bool` — Atomically claim a policy
- `complete_renewal(policy_id: str, success: bool, new_policy_id: str = None) -> None` — Mark renewal complete
- `get_policy_status(policy_id: str) -> PolicyStatus` — Get current status (cached)
- `get_pending_policies() -> List[str]` — Get all policies waiting to be claimed

**Requirements:**
- Implement caching to avoid 100ms database calls on status checks
- Add concurrency control for claim operations (locking/atomic operations)
- Ensure < 20ms latency for status checks
- Fire-and-forget pattern for persisting to the slow carrier repository

### PolicyStatusMiddleware (`src/middleware/policy_status.py`)
**Status:** Needs implementation

**Task:** Implement the middleware

**Requirements:**
- Intercept requests to `/api/policy/*/status` endpoints
- Add `X-Cache-Hit: true/false` header to indicate cache status
- Add `X-Response-Time-Ms` header with actual response time
- Ensure cached responses complete in <20ms

### Tests (`tests/`)
**Status:** Test files provided with stubs

**Task:** Implement all test methods

**Requirements:**
- `test_claim_policy_returns_false_when_already_claimed`
- `test_concurrent_claims_only_one_succeeds`
- `test_status_response_under_20ms`
- Middleware tests for cache behavior

---

## 5. Provided Code (DO NOT MODIFY)

### `CarrierIntegrationRepository` (`src/repositories/carrier_integration.py`)
```python
# This simulates your slow carrier integration system
# DO NOT MODIFY THIS FILE

class CarrierIntegrationRepository:
    async def get_policy(self, policy_id: str) -> PolicyData:
        """Gets policy data. Simulated 100ms latency."""
        
    async def submit_renewal(self, policy_id: str) -> RenewalResult:
        """Submits renewal to carrier. Simulated 100ms latency."""
        
    async def get_renewal_status(self, policy_id: str) -> str:
        """Gets renewal status. Simulated 100ms latency."""
```

### Test Policies (pre-seeded data)
- `POL-ALPHA-001`: Active policy, expires in 30 days
- `POL-BETA-002`: Active policy, expires in 15 days  
- `POL-GAMMA-003`: Already in renewal process (status: PROCESSING)
- `POL-DELTA-004`: Renewal completed (status: COMPLETED)
- `POL-EPSILON-005`: Renewal failed (status: FAILED)

### Policy Statuses
```python
class PolicyStatus(Enum):
    PENDING = "pending"        # In queue, waiting to be claimed
    PROCESSING = "processing"  # Claimed by a worker, renewal in progress
    COMPLETED = "completed"    # Renewal successful
    FAILED = "failed"          # Renewal failed
    NOT_FOUND = "not_found"    # Policy not in the system
```

---

## 6. Success Criteria

Your implementation is complete when:
- [ ] All tests implemented and passing (`pytest`)
- [ ] `RenewalQueueService.claim_policy()` is atomic (no duplicate claims)
- [ ] Middleware registered and caching policy status
- [ ] Status endpoint responds in <20ms (after cache warm-up)
- [ ] Concurrency test passes: 3 concurrent claims = 1 success, 2 failures
- [ ] Background job pattern implemented (fire-and-forget for slow operations)

---

## 7. Testing

### Run Tests
```bash
pytest -v
```

### Test the API
```bash
# Start the API
uvicorn src.main:app --reload

# Queue a policy for renewal
curl -X POST http://localhost:8000/api/policy/POL-TEST-001/queue \
  -H "Content-Type: application/json" \
  -d '{"expiry_date": "2024-03-15"}'

# Check policy status (should be fast after first call)
curl http://localhost:8000/api/policy/POL-TEST-001/status

# Claim a policy as a worker
curl -X POST http://localhost:8000/api/policy/POL-TEST-001/claim \
  -H "X-Worker-Id: worker-1"

# Complete a renewal
curl -X POST http://localhost:8000/api/policy/POL-TEST-001/complete \
  -H "Content-Type: application/json" \
  -d '{"success": true, "new_policy_id": "POL-TEST-001-R"}'
```

---

## 8. Evaluation Criteria

We're looking for:
1. **Correctness** - Does the concurrency test pass? No duplicate renewals?
2. **Performance** - Is status latency under 20ms after cache warm-up?
3. **Code Quality** - Clean, readable, well-organized
4. **Testing** - Comprehensive tests that verify requirements
5. **Architecture** - Sensible separation of concerns, proper use of async patterns

---

## 9. Bonus Points

If you finish early, consider:
- Implementing a simple rate limiter per worker
- Adding telemetry/metrics (request count, cache hit rate)
- Implementing a dead-letter queue for failed renewals
- Adding retry logic with exponential backoff

---

## Questions?

If anything is unclear, make reasonable assumptions and document them. We're more interested in your problem-solving approach than perfect requirements interpretation.

Good luck! 🚀
