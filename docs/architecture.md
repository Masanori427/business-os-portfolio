# Architecture and design decisions

```mermaid
flowchart TD
 A[Synthetic intake] --> B[Process catalog]
 B --> C[Classifier adapter]
 C --> D[Validate structured proposal]
 D --> E[Human review]
 E --> F[Approved ticket draft]
 D --> G[Manual review on failure]
 F --> H[Evaluation and feedback]
```

The wider Business OS models process definitions and execution separately. A ticket references the process governing work; revision pinning preserves historical meaning. The reference sample deliberately uses a small fixed catalog instead of importing proprietary schemas.

## Decisions
- Treat model outputs as untrusted proposals; validate against an allowlist and route unknown or failed responses to manual review.
- No automatic side effects. Approval is required before a ticket draft is returned; the sample does not persist or send anything.
- Use a deterministic baseline and a separately selected live adapter. Offline tests cannot establish model quality.
- Minimize data sent to the model. Never commit credentials or real work records.
- Keep GitHub as source of truth. No hosted application or new infrastructure is introduced.

## Production gaps
Authentication and authorization, durable audit records, idempotent writes, retrieval with access checks, prompt/version tracking, rate limiting, retry policies, monitoring, representative labeled evaluations, privacy and adversarial testing, and operational acceptance remain future work. Human approval in this local sample is a function argument, not an authenticated authorization mechanism.
