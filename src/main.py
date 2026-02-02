"""
Quandri Policy Renewal Automation API

Main entry point for the FastAPI application.
"""

from typing import Optional
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from src.repositories.carrier_integration import CarrierIntegrationRepository, PolicyStatus
from src.services.renewal_queue_service import RenewalQueueService
from src.middleware.policy_status import PolicyStatusMiddleware

app = FastAPI(
    title="Quandri Policy Renewal Automation API",
    description="Technical Assessment: Policy Renewal Queue System",
    version="1.0.0"
)

# Initialize repository (singleton - simulates persistent carrier integration)
repository = CarrierIntegrationRepository()

# Initialize renewal service
# TODO: Uncomment once RenewalQueueService is implemented
# renewal_service = RenewalQueueService(repository)

# Register middleware
# TODO: Uncomment once middleware is implemented
# app.add_middleware(PolicyStatusMiddleware, renewal_service=renewal_service)


# ============================================================================
# Request/Response Models
# ============================================================================

class QueuePolicyRequest(BaseModel):
    """Request body for queueing a policy for renewal."""
    expiry_date: str  # Format: YYYY-MM-DD


class CompleteRenewalRequest(BaseModel):
    """Request body for completing a renewal."""
    success: bool
    new_policy_id: Optional[str] = None
    error_message: Optional[str] = None


class PolicyStatusResponse(BaseModel):
    """Response for policy status check."""
    policy_id: str
    status: str
    message: str


class ClaimResponse(BaseModel):
    """Response for claim attempt."""
    policy_id: str
    claimed: bool
    worker_id: Optional[str] = None
    message: str


# ============================================================================
# Endpoints
# ============================================================================

@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "policy-renewal-automation",
        "version": "1.0.0"
    }


@app.post("/api/policy/{policy_id}/queue")
async def queue_policy_for_renewal(policy_id: str, request: QueuePolicyRequest):
    """
    Queue a policy for renewal processing.
    
    This endpoint adds a policy to the renewal queue with PENDING status.
    """
    # TODO: Implement once RenewalQueueService is ready
    # success = await renewal_service.queue_policy(policy_id, request.expiry_date)
    # if not success:
    #     raise HTTPException(status_code=409, detail="Policy already in renewal queue")
    # return {"policy_id": policy_id, "status": "pending", "message": "Policy queued for renewal"}
    
    return {
        "policy_id": policy_id,
        "status": "not_implemented",
        "message": "RenewalQueueService not implemented yet"
    }


@app.get("/api/policy/{policy_id}/status")
async def get_policy_status(policy_id: str):
    """
    Get the renewal status for a policy.
    
    This endpoint should return quickly (<20ms after cache warm-up).
    Check the X-Cache-Hit and X-Response-Time-Ms headers.
    """
    # TODO: Implement once RenewalQueueService is ready
    # status = await renewal_service.get_policy_status(policy_id)
    # return PolicyStatusResponse(
    #     policy_id=policy_id,
    #     status=status.value,
    #     message=f"Policy status: {status.value}"
    # )
    
    return PolicyStatusResponse(
        policy_id=policy_id,
        status="not_implemented",
        message="RenewalQueueService not implemented yet"
    )


@app.post("/api/policy/{policy_id}/claim")
async def claim_policy(
    policy_id: str,
    x_worker_id: str = Header(..., alias="X-Worker-Id")
):
    """
    Claim a policy for processing.
    
    This operation is atomic - only one worker can successfully claim a policy.
    Workers must include their X-Worker-Id header.
    """
    # TODO: Implement once RenewalQueueService is ready
    # success = await renewal_service.claim_policy(policy_id, x_worker_id)
    # if not success:
    #     return ClaimResponse(
    #         policy_id=policy_id,
    #         claimed=False,
    #         message="Policy not available for claiming (not found, already claimed, or not pending)"
    #     )
    # return ClaimResponse(
    #     policy_id=policy_id,
    #     claimed=True,
    #     worker_id=x_worker_id,
    #     message="Policy successfully claimed for processing"
    # )
    
    return ClaimResponse(
        policy_id=policy_id,
        claimed=False,
        message="RenewalQueueService not implemented yet"
    )


@app.post("/api/policy/{policy_id}/complete")
async def complete_renewal(policy_id: str, request: CompleteRenewalRequest):
    """
    Mark a renewal as complete (success or failure).
    
    Only the worker that claimed the policy should call this endpoint.
    """
    # TODO: Implement once RenewalQueueService is ready
    # success = await renewal_service.complete_renewal(
    #     policy_id,
    #     request.success,
    #     request.new_policy_id,
    #     request.error_message
    # )
    # if not success:
    #     raise HTTPException(
    #         status_code=400,
    #         detail="Cannot complete renewal: policy not found or not in PROCESSING status"
    #     )
    # status = "completed" if request.success else "failed"
    # return {"policy_id": policy_id, "status": status, "message": f"Renewal marked as {status}"}
    
    return {
        "policy_id": policy_id,
        "status": "not_implemented",
        "message": "RenewalQueueService not implemented yet"
    }


@app.get("/api/queue/pending")
async def get_pending_policies():
    """
    Get all policies that are pending (waiting to be claimed).
    
    Workers can use this to find policies to process.
    """
    # TODO: Implement once RenewalQueueService is ready
    # pending = await renewal_service.get_pending_policies()
    # return {"pending_policies": pending, "count": len(pending)}
    
    return {
        "pending_policies": [],
        "count": 0,
        "message": "RenewalQueueService not implemented yet"
    }


@app.get("/api/policy/{policy_id}")
async def get_policy_details(policy_id: str):
    """
    Get full policy details from the carrier system.
    
    Note: This calls the slow carrier API directly (~100ms).
    Use sparingly - prefer the cached /status endpoint for status checks.
    """
    policy = await repository.get_policy(policy_id)
    if policy is None:
        raise HTTPException(status_code=404, detail=f"Policy {policy_id} not found")
    
    return {
        "policy_id": policy.policy_id,
        "holder_name": policy.holder_name,
        "policy_type": policy.policy_type,
        "premium": policy.premium,
        "expiry_date": policy.expiry_date,
        "carrier": policy.carrier
    }


# ============================================================================
# Startup Event
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """
    Called when the application starts.
    
    TODO: Warm the cache here by calling renewal_service.warm_cache()
    """
    # TODO: Uncomment once RenewalQueueService is ready
    # await renewal_service.warm_cache()
    pass
