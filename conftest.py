"""
Pytest configuration and fixtures for the Policy Renewal Automation Engine.
"""

import pytest


# Configure pytest-asyncio
pytest_plugins = ('pytest_asyncio',)


@pytest.fixture
def anyio_backend():
    """Required for async test support."""
    return 'asyncio'


@pytest.fixture
def policy_ids():
    """Pre-defined policy IDs for testing."""
    return {
        "active_30_days": "POL-ALPHA-001",
        "active_15_days": "POL-BETA-002",
        "processing": "POL-GAMMA-003",
        "completed": "POL-DELTA-004",
        "failed": "POL-EPSILON-005",
    }


@pytest.fixture
def worker_ids():
    """Pre-defined worker IDs for testing."""
    return [f"worker-{i}" for i in range(1, 11)]
