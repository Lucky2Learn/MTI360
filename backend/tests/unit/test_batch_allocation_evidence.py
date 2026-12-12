"""Migration 0015 protects every allocation column written at creation (PR #40 review).

Without a database: a column added to ``batch_allocations`` later must be either
protected by the trigger or deliberately listed here as changed by the
ACTIVE → ENDED transition. The behaviour itself is proven against PostgreSQL in
``tests/integration/test_batches_schema.py``.
"""

import importlib.util
from pathlib import Path
from types import ModuleType

from app.modules.batches.models import BatchAllocation

MIGRATION = (
    Path(__file__).resolve().parents[2]
    / "migrations"
    / "versions"
    / "0015_batch_allocation_evidence.py"
)
# Written by ACTIVE → ENDED only (and the optimistic-lock bookkeeping that goes with it).
TRANSITION = {
    "status",
    "end_reason",
    "end_note",
    "ended_at",
    "ended_by_membership_id",
    "updated_at",
    "version",
}
REQUIRED = {
    "tenant_id",
    "batch_id",
    "course_id",
    "campus_id",
    "admission_id",
    "student_id",
    "payment_basis",
    "override_reason",
    "override_invoice_state",
    "override_outstanding_minor",
    "transferred_from_id",
    "allocated_at",
    "allocated_by_membership_id",
}


def _migration() -> ModuleType:
    spec = importlib.util.spec_from_file_location("migration_0015", MIGRATION)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_every_column_is_protected_or_written_by_the_transition() -> None:
    evidence = set(_migration().EVIDENCE)
    columns = {column.name for column in BatchAllocation.__table__.columns}
    assert evidence >= REQUIRED
    assert not evidence & TRANSITION
    assert evidence | TRANSITION == columns


def test_the_trigger_compares_each_protected_column_and_inserts_active_only() -> None:
    migration = _migration()
    body = migration.COUNT_BODY
    for column in migration.EVIDENCE:
        assert f"NEW.{column} IS DISTINCT FROM OLD.{column}" in body, column
    assert "IF NEW.status <> 'ACTIVE' THEN" in body
    assert "IF OLD.status = 'ENDED'" in body
    assert "SECURITY DEFINER" not in body
