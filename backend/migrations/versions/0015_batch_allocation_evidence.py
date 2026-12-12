# SQL is assembled only from the frozen constants below (no input): S608 is a false positive.
# ruff: noqa: S608
"""Batch allocations: all creation evidence is immutable (PR #40 review, ADR-0025).

Revision ID: 0015
Revises: 0014
Create Date: 2026-11-21

``0014``'s trigger protected an allocation's tenant, batch, admission, student,
payment basis and allocation time, and froze an ``ENDED`` row. It let an
``ACTIVE`` row's course, campus, override evidence, transfer link, allocating
member, ``id`` and ``created_at`` change. This revision replaces the function
body only (the trigger, its name, ``SECURITY INVOKER``, RLS and privileges are
unchanged):

* every column written when the allocation is created is immutable;
* a row is inserted ``ACTIVE`` (an ``ENDED`` row cannot be inserted, so the end
  fields are written only by the transition below);
* the only permitted change is ``ACTIVE`` → ``ENDED``, which sets
  ``end_reason``, ``end_note``, ``ended_at`` and ``ended_by_membership_id``
  (``ck_batch_allocations_ended`` and ``_end_note`` require them) and frees the
  seat; ``updated_at`` and ``version`` may change with it;
* an ``ENDED`` row cannot be changed at all (``MT015``, as before).

No data changes. A new revision, not an edit of ``0014``: databases already at
``0014`` (tests, seed verification) receive it by a normal upgrade. The
downgrade restores the ``0014`` body exactly.
"""

from collections.abc import Sequence

from alembic import op

revision: str = "0015"
down_revision: str | None = "0014"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

# --- Frozen copies at this revision (never import app code into migrations) -----------
COUNT_FUNCTION = "batch_allocations_count"
NOT_OPEN_ERRCODE = "MT014"
IMMUTABLE_ERRCODE = "MT015"
# Written once, when the allocation is created.
EVIDENCE = (
    "id",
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
    "created_at",
)
CHANGED = "\n               OR ".join(
    f"NEW.{column} IS DISTINCT FROM OLD.{column}" for column in EVIDENCE
)
HISTORY_MESSAGE = "an allocation''s history cannot be changed"

COUNT_BODY = f"""
        BEGIN
            IF TG_OP = 'INSERT' THEN
                IF NEW.status <> 'ACTIVE' THEN
                    RAISE EXCEPTION '{HISTORY_MESSAGE}'
                        USING ERRCODE = '{IMMUTABLE_ERRCODE}';
                END IF;
                UPDATE batches SET allocated_count = allocated_count + 1
                 WHERE tenant_id = NEW.tenant_id AND id = NEW.batch_id
                   AND status = 'OPEN';
                IF NOT FOUND THEN
                    RAISE EXCEPTION 'students are allocated only to an open batch'
                        USING ERRCODE = '{NOT_OPEN_ERRCODE}';
                END IF;
                RETURN NEW;
            END IF;
            IF OLD.status = 'ENDED'
               OR {CHANGED} THEN
                RAISE EXCEPTION '{HISTORY_MESSAGE}'
                    USING ERRCODE = '{IMMUTABLE_ERRCODE}';
            END IF;
            IF NEW.status = 'ENDED' THEN
                UPDATE batches SET allocated_count = allocated_count - 1
                 WHERE tenant_id = OLD.tenant_id AND id = OLD.batch_id;
            END IF;
            RETURN NEW;
        END
"""

# The 0014 body, verbatim, for the downgrade.
COUNT_BODY_0014 = f"""
        BEGIN
            IF TG_OP = 'INSERT' THEN
                IF NEW.status = 'ACTIVE' THEN
                    UPDATE batches SET allocated_count = allocated_count + 1
                     WHERE tenant_id = NEW.tenant_id AND id = NEW.batch_id
                       AND status = 'OPEN';
                    IF NOT FOUND THEN
                        RAISE EXCEPTION 'students are allocated only to an open batch'
                            USING ERRCODE = '{NOT_OPEN_ERRCODE}';
                    END IF;
                END IF;
                RETURN NEW;
            END IF;
            IF OLD.status = 'ENDED'
               OR NEW.tenant_id IS DISTINCT FROM OLD.tenant_id
               OR NEW.batch_id IS DISTINCT FROM OLD.batch_id
               OR NEW.admission_id IS DISTINCT FROM OLD.admission_id
               OR NEW.student_id IS DISTINCT FROM OLD.student_id
               OR NEW.payment_basis IS DISTINCT FROM OLD.payment_basis
               OR NEW.allocated_at IS DISTINCT FROM OLD.allocated_at THEN
                RAISE EXCEPTION 'an allocation''s history cannot be changed'
                    USING ERRCODE = '{IMMUTABLE_ERRCODE}';
            END IF;
            IF OLD.status = 'ACTIVE' AND NEW.status = 'ENDED' THEN
                UPDATE batches SET allocated_count = allocated_count - 1
                 WHERE tenant_id = OLD.tenant_id AND id = OLD.batch_id;
            END IF;
            RETURN NEW;
        END
"""


def _replace(body: str) -> None:
    # Same signature: the trigger keeps pointing at the function, and the owner,
    # SECURITY INVOKER and privileges are kept by CREATE OR REPLACE.
    op.execute(
        f"CREATE OR REPLACE FUNCTION {COUNT_FUNCTION}() RETURNS trigger "
        f"LANGUAGE plpgsql AS $${body}$$"
    )


def upgrade() -> None:
    _replace(COUNT_BODY)


def downgrade() -> None:
    _replace(COUNT_BODY_0014)
