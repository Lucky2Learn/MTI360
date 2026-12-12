# Enquiry consent and privacy notice — DRAFT FOR REVIEW

> **Status: draft for legal and product review. Not legal advice and not approved.** The wording below is what the hosted enquiry page shows today (Phase 02-4, [ADR-0024](../adr/0024-public-enquiry.md)). It must be reviewed against the Digital Personal Data Protection Act, 2023 and each institute's own policies before production use.

> **Not for production.** Public enquiry must **not** be enabled in production (no institute host issued there, no production traffic to the enquiry page) until **both** are complete: (1) a legal review approves this wording, and (2) a retention workflow, meaning what happens to enquiry data at the end of the period (deletion or anonymisation), is approved, designed, built and tested. Neither is done. No automatic deletion exists, and none may be added without that approval.

- **Consent version:** `enquiry-2026-10` (`backend/app/modules/enquiries/domain.py`, `CONSENT_VERSION`). Any change to the wording below needs a new version; the page then refuses submissions made with the old one (the visitor is asked to reload).
- **Retention:** **12 months**, inserted where `{months}` appears. The period is part of this version's wording (`CONSENT_RETENTION_MONTHS`), not a free setting: `ENQUIRY_RETENTION_MONTHS` must equal it or the API refuses to start. A different period needs a new consent version and a new review.
- **Enforced by tests:** `backend/tests/unit/test_public_enquiry_rules.py` pins the exact consent text, privacy notice and retention period of every version. Changing any of them without adding a new version (with its wording) fails the build.

### Issuing a new consent version

1. Agree the new wording and period in review; update this document.
2. Change `consent_text` / `privacy_notice` / `CONSENT_RETENTION_MONTHS` and set a new `CONSENT_VERSION` (`enquiry-YYYY-MM`).
3. Add the new version and its exact wording to `CONSENT_WORDING` in the test; keep the earlier versions (they are the record of what earlier leads agreed to).
4. Set `ENQUIRY_RETENTION_MONTHS` to the new period in every environment at deployment.

## Consent (mandatory checkbox)

> I agree that **{institute}** may use the details in this form to answer my enquiry and to contact me about its courses by email, phone or message. My details are kept for up to **{months}** months and are not shared with other institutes.

## Privacy notice (shown above the submit button)

> **{institute}** receives your enquiry through MTI 360, which hosts this page for the institute. We collect only your name, contact details, the course you are interested in and your message, and use them only to respond to you. We keep them for up to **{months}** months. To see, correct or delete your details, contact **{institute}**.

## What is collected and recorded

| Data | Why | Where |
|---|---|---|
| Name; email and/or phone | To respond (at least one contact) | `leads` |
| Course (optional) | To route the enquiry | `leads.interested_course_id` |
| Message (optional, ≤ 1,000 characters) | The enquiry itself | the lead's first note |
| Consent version and time | Evidence of consent | `leads.consent_version`, `leads.consented_at`; retention months in the `CREATED` activity |

Not collected: date of birth, address, documents, IP address (used transiently for rate limiting only, as a hash in Redis), tracking identifiers.

## Open questions for the reviewers

1. Is "contact me about its courses" within the purpose of answering the enquiry, or a separate consent (marketing)?
2. Does each institute act as data fiduciary with MTI 360 as processor, and does the notice need the institute's contact details and a grievance officer?
3. Is 12 months appropriate; what happens at expiry (deletion or anonymisation)? No deletion job exists yet, and public enquiry stays out of production until this is decided and built.
4. Language versions (English only today).
