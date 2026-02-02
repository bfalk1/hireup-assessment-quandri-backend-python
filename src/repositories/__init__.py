"""
Repository layer for the Policy Renewal Automation Engine.

IMPORTANT: The CarrierIntegrationRepository is provided and MUST NOT be modified.
It simulates a slow external carrier integration with ~100ms latency.
"""

from src.repositories.carrier_integration import (
    CarrierIntegrationRepository,
    PolicyStatus,
    PolicyData,
    RenewalRecord,
    RenewalResult,
)

__all__ = [
    "CarrierIntegrationRepository",
    "PolicyStatus",
    "PolicyData",
    "RenewalRecord",
    "RenewalResult",
]
