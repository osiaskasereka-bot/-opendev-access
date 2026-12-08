# Proposed architecture

The first milestone focuses on local Python wheelhouse inventories. The prototype uses only the Python standard library and makes no network requests.

## Planned layers

1. Acquisition: established package manager downloads compatible wheels from trusted sources.
2. Inventory: deterministic metadata and streaming SHA-256 digests.
3. Transfer: future resumable synchronization, atomic writes and integrity checks.
4. Local access: future shared cache and platform compatibility metadata.
5. Installation: established package manager uses local artifacts without an index.
6. Evaluation: reproducible metrics and opt-in feedback.

## Trust boundaries

A digest establishes consistency with a manifest, not publisher identity. Authenticate manifests independently. Future cache isolation, signing and transfer security require design and review.

## Non-goals for initial prototype

No dependency resolver, package mirror server, remote execution, telemetry, signing, automated installation or unverified performance claims.
