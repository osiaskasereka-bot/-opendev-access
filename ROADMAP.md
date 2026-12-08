# Six-month development roadmap

Proposed milestones, subject to validation and feedback.

| Month | Deliverable | Acceptance evidence |
| --- | --- | --- |
| 1 | Python wheelhouse and offline installation workflow | Unit tests and clean-environment demonstration |
| 2 | Reproducible bundles and resumable transfers | Pinned requirements, rejected corruption and interruption tests |
| 3 | Local shared cache prototype | Two clients, measured transferred bytes |
| 4 | Security and portability | Threat model, authenticated manifest design, Windows and Linux tests |
| 5 | Documentation and pilot evaluation | French and English guides; consent-based feedback if volunteers are available |
| 6 | Public release candidate | Reproducible benchmarks, limitations and maintenance plan |

## Evaluation

Compare repeated ordinary installations with the shared-cache workflow for identical package versions and compatible platform tags. Measure bytes transferred, completion rate, recovery after interruption, elapsed time and storage overhead. Record hardware, network conditions and commands. Publish negative as well as positive findings.

No partnerships, external users or savings are claimed until verified.
