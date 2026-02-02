"""
Policy Status Middleware

TODO: Implement this middleware to track response times and cache behavior.

Requirements:
- Intercept requests to policy status endpoints
- Add X-Cache-Hit header (true/false) to indicate if response came from cache
- Add X-Response-Time-Ms header with actual response time in milliseconds
- Ensure cached responses complete in <20ms
"""

import time
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from src.services.renewal_queue_service import RenewalQueueService


class PolicyStatusMiddleware(BaseHTTPMiddleware):
    """
    Middleware that tracks policy status response performance.
    
    This middleware:
    1. Measures response time for policy status requests
    2. Adds cache hit/miss information to response headers
    3. Helps verify the <20ms requirement is being met
    
    Headers added:
    - X-Cache-Hit: "true" or "false"
    - X-Response-Time-Ms: Response time in milliseconds (e.g., "5.23")
    """

    def __init__(self, app, renewal_service: RenewalQueueService):
        super().__init__(app)
        self._renewal_service = renewal_service

    async def dispatch(self, request: Request, call_next) -> Response:
        """
        Process the request and add performance headers.
        
        TODO: Implement the middleware:
        
        1. Record start time at the beginning of request processing
        
        2. Call the next handler: response = await call_next(request)
        
        3. Calculate response time: elapsed_ms = (end_time - start_time) * 1000
        
        4. For policy status requests (path matches /api/policy/{id}/status):
           - Extract policy_id from the path
           - Check if this was a cache hit using renewal_service.was_cache_hit()
           - Add X-Cache-Hit header
        
        5. Add X-Response-Time-Ms header to all responses
        
        6. Return the response
        
        Hints:
        - Use time.perf_counter() for precise timing
        - Path pattern: request.url.path might be "/api/policy/POL-123/status"
        - Parse the policy_id from the path
        """
        # TODO: Implement performance tracking
        
        # For now, just pass through
        response = await call_next(request)
        return response


class RenewalRateLimitMiddleware(BaseHTTPMiddleware):
    """
    BONUS: Rate limiting middleware for renewal claims.
    
    This is optional - implement if you finish the main requirements early.
    
    Purpose:
    - Prevent workers from overwhelming the system with claim requests
    - Limit each worker to N claims per minute
    """

    def __init__(self, app, max_claims_per_minute: int = 10):
        super().__init__(app)
        self._max_claims = max_claims_per_minute
        # TODO: Add rate limiting data structures
        # Hint: Use a dict[worker_id, list[timestamp]] to track recent claims

    async def dispatch(self, request: Request, call_next) -> Response:
        """
        TODO (BONUS): Implement rate limiting for claim requests.
        
        For POST requests to /api/policy/{id}/claim:
        - Extract worker_id from X-Worker-Id header
        - Check if worker has exceeded rate limit
        - Return 429 Too Many Requests if limit exceeded
        - Otherwise, proceed with request
        """
        response = await call_next(request)
        return response
