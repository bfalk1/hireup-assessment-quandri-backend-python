"""
Carrier Integration Repository

This simulates the slow legacy carrier integration system with ~100ms latency per operation.
DO NOT call this directly on every request - you must implement caching!

IMPORTANT: DO NOT MODIFY THIS FILE.
This class is provided as-is and must be used as specified.
"""

import asyncio
from typing import Dict, Optional, List
from dataclasses import dataclass
from enum import Enum
from datetime import datetime, timedelta


class PolicyStatus(Enum):
    """Status of a policy in the renewal queue."""
    PENDING = "pending"        # In queue, waiting to be claimed
    PROCESSING = "processing"  # Claimed by a worker, renewal in progress
    COMPLETED = "completed"    # Renewal successful
    FAILED = "failed"          # Renewal failed
    NOT_FOUND = "not_found"    # Policy not in the system


@dataclass
class PolicyData:
    """Policy information from the carrier system."""
    policy_id: str
    holder_name: str
    policy_type: str
    premium: float
    expiry_date: str
    carrier: str


@dataclass
class RenewalRecord:
    """Record of a policy in the renewal queue."""
    policy_id: str
    status: PolicyStatus
    queued_at: datetime
    claimed_by: Optional[str] = None
    claimed_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    new_policy_id: Optional[str] = None
    error_message: Optional[str] = None


@dataclass
class RenewalResult:
    """Result of a renewal submission to the carrier."""
    success: bool
    new_policy_id: Optional[str] = None
    error_message: Optional[str] = None


class CarrierIntegrationRepository:
    """
    Carrier integration repository that simulates slow external carrier APIs.
    This has a simulated latency of ~100ms per operation.
    
    DO NOT MODIFY THIS CLASS.
    """

    def __init__(self):
        # In-memory storage for simulation purposes
        # In a real scenario, this would be external carrier APIs and a database
        self._policies: Dict[str, PolicyData] = {
            "POL-ALPHA-001": PolicyData(
                policy_id="POL-ALPHA-001",
                holder_name="Acme Corporation",
                policy_type="Commercial General Liability",
                premium=12500.00,
                expiry_date=(datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d"),
                carrier="Intact Insurance"
            ),
            "POL-BETA-002": PolicyData(
                policy_id="POL-BETA-002",
                holder_name="TechStart Inc",
                policy_type="Professional Liability",
                premium=8500.00,
                expiry_date=(datetime.now() + timedelta(days=15)).strftime("%Y-%m-%d"),
                carrier="Aviva Canada"
            ),
            "POL-GAMMA-003": PolicyData(
                policy_id="POL-GAMMA-003",
                holder_name="BuildRight Construction",
                policy_type="Contractors Equipment",
                premium=15000.00,
                expiry_date=(datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d"),
                carrier="Wawanesa Insurance"
            ),
            "POL-DELTA-004": PolicyData(
                policy_id="POL-DELTA-004",
                holder_name="FreshFoods Market",
                policy_type="Commercial Property",
                premium=22000.00,
                expiry_date=(datetime.now() + timedelta(days=45)).strftime("%Y-%m-%d"),
                carrier="Intact Insurance"
            ),
            "POL-EPSILON-005": PolicyData(
                policy_id="POL-EPSILON-005",
                holder_name="SafeDrive Logistics",
                policy_type="Commercial Auto",
                premium=35000.00,
                expiry_date=(datetime.now() + timedelta(days=10)).strftime("%Y-%m-%d"),
                carrier="Northbridge Insurance"
            ),
        }
        
        self._renewal_queue: Dict[str, RenewalRecord] = {
            "POL-GAMMA-003": RenewalRecord(
                policy_id="POL-GAMMA-003",
                status=PolicyStatus.PROCESSING,
                queued_at=datetime.now() - timedelta(hours=2),
                claimed_by="worker-auto-1",
                claimed_at=datetime.now() - timedelta(hours=1)
            ),
            "POL-DELTA-004": RenewalRecord(
                policy_id="POL-DELTA-004",
                status=PolicyStatus.COMPLETED,
                queued_at=datetime.now() - timedelta(days=1),
                claimed_by="worker-auto-2",
                claimed_at=datetime.now() - timedelta(hours=20),
                completed_at=datetime.now() - timedelta(hours=19),
                new_policy_id="POL-DELTA-004-R1"
            ),
            "POL-EPSILON-005": RenewalRecord(
                policy_id="POL-EPSILON-005",
                status=PolicyStatus.FAILED,
                queued_at=datetime.now() - timedelta(days=2),
                claimed_by="worker-auto-1",
                claimed_at=datetime.now() - timedelta(days=2, hours=-1),
                completed_at=datetime.now() - timedelta(days=2, hours=-2),
                error_message="Carrier rejected renewal: Policy holder has outstanding claims"
            ),
        }
        
        self._lock = asyncio.Lock()

    async def get_policy(self, policy_id: str) -> Optional[PolicyData]:
        """
        Gets policy data from the carrier system.
        Simulated latency: ~100ms
        
        Returns:
            PolicyData if found, None otherwise
        """
        await asyncio.sleep(0.1)  # Simulate carrier API latency
        
        async with self._lock:
            return self._policies.get(policy_id)

    async def get_renewal_record(self, policy_id: str) -> Optional[RenewalRecord]:
        """
        Gets the renewal record for a policy.
        Simulated latency: ~100ms
        
        Returns:
            RenewalRecord if found, None otherwise
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            return self._renewal_queue.get(policy_id)

    async def get_renewal_status(self, policy_id: str) -> PolicyStatus:
        """
        Gets the renewal status for a policy.
        Simulated latency: ~100ms
        
        Returns:
            PolicyStatus enum value
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            record = self._renewal_queue.get(policy_id)
            if record is None:
                return PolicyStatus.NOT_FOUND
            return record.status

    async def queue_policy_for_renewal(
        self, 
        policy_id: str, 
        expiry_date: str
    ) -> bool:
        """
        Adds a policy to the renewal queue.
        Simulated latency: ~100ms
        
        Returns:
            True if queued successfully, False if already in queue
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            if policy_id in self._renewal_queue:
                return False  # Already in queue
            
            self._renewal_queue[policy_id] = RenewalRecord(
                policy_id=policy_id,
                status=PolicyStatus.PENDING,
                queued_at=datetime.now()
            )
            return True

    async def claim_policy_for_processing(
        self, 
        policy_id: str, 
        worker_id: str
    ) -> bool:
        """
        Attempts to claim a policy for processing.
        Simulated latency: ~100ms
        
        This is the database-level claim operation. Due to latency,
        you should NOT rely on this alone for concurrency control.
        
        Returns:
            True if claimed successfully, False if not available
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            record = self._renewal_queue.get(policy_id)
            if record is None:
                return False  # Not in queue
            if record.status != PolicyStatus.PENDING:
                return False  # Already claimed or processed
            
            record.status = PolicyStatus.PROCESSING
            record.claimed_by = worker_id
            record.claimed_at = datetime.now()
            return True

    async def complete_renewal(
        self,
        policy_id: str,
        success: bool,
        new_policy_id: Optional[str] = None,
        error_message: Optional[str] = None
    ) -> bool:
        """
        Marks a renewal as complete (success or failure).
        Simulated latency: ~100ms
        
        Returns:
            True if updated successfully, False if not found or not processing
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            record = self._renewal_queue.get(policy_id)
            if record is None:
                return False
            if record.status != PolicyStatus.PROCESSING:
                return False  # Can only complete if processing
            
            record.status = PolicyStatus.COMPLETED if success else PolicyStatus.FAILED
            record.completed_at = datetime.now()
            record.new_policy_id = new_policy_id
            record.error_message = error_message
            return True

    async def submit_renewal_to_carrier(self, policy_id: str) -> RenewalResult:
        """
        Submits a renewal request to the carrier system.
        Simulated latency: ~100ms
        
        This simulates the actual carrier API call.
        In reality, this would involve complex API interactions.
        
        Returns:
            RenewalResult with success status and new policy ID if successful
        """
        await asyncio.sleep(0.1)  # Simulate carrier API latency
        
        async with self._lock:
            policy = self._policies.get(policy_id)
            if policy is None:
                return RenewalResult(
                    success=False,
                    error_message=f"Policy {policy_id} not found in carrier system"
                )
            
            # Simulate 90% success rate
            import random
            if random.random() < 0.9:
                new_policy_id = f"{policy_id}-R{random.randint(1, 999)}"
                return RenewalResult(success=True, new_policy_id=new_policy_id)
            else:
                return RenewalResult(
                    success=False,
                    error_message="Carrier system temporarily unavailable"
                )

    async def get_pending_policies(self) -> List[str]:
        """
        Gets all policy IDs that are pending (not yet claimed).
        Simulated latency: ~100ms
        
        Returns:
            List of policy IDs with PENDING status
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            return [
                policy_id 
                for policy_id, record in self._renewal_queue.items()
                if record.status == PolicyStatus.PENDING
            ]

    async def get_all_renewal_records(self) -> Dict[str, RenewalRecord]:
        """
        Gets all renewal records (for admin/debugging).
        Simulated latency: ~100ms
        
        Returns:
            Dictionary of all renewal records
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            return dict(self._renewal_queue)
