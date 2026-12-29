# Synthetic data map

## Status

**Synthetic flow. Fictional systems and owners.** This map shows how a London and Houston oncology AI company could structure diligence evidence. It does not describe Case45 internal systems.

```mermaid
flowchart LR
    A[Synthetic hospital or research partner] -->|Coded tissue image and limited clinical metadata| B[Synthetic London intake gateway]
    B --> C{Synthetic role and lawful basis check}
    C -->|Controller activity| D[Synthetic UK research workspace]
    C -->|Processor activity| E[Synthetic customer instruction queue]
    D -->|Coded analysis package| F[Synthetic Houston laboratory workspace]
    E -->|Coded analysis package| F
    F --> G[Synthetic model inference service]
    G --> H[Synthetic result and quality review]
    H -->|Result to authorised recipient| A
    D --> I[Synthetic retention and deletion queue]
    F --> I
    G --> J[Synthetic model change and monitoring log]
    K[Synthetic rights request] --> L[Synthetic identity and role routing]
    L --> D
    L --> F
    M[Synthetic security monitoring] -.-> B
    M -.-> D
    M -.-> F
    M -.-> G
```

## Synthetic flow register

| Flow | Synthetic source | Synthetic destination | Synthetic data | Main decision |
|---|---|---|---|---|
| F01 | Partner portal | London intake gateway | Coded tissue image. Limited clinical metadata. Partner reference | Is the company controller, joint controller or processor for this activity? |
| F02 | London intake gateway | UK research workspace | Pseudonymised research record | Which Article 6 basis and Article 9 condition apply? |
| F03 | London workspace | Houston laboratory workspace | Coded image. Minimum metadata. Transfer ID | Is the UK-US data bridge available, or is an IDTA or UK addendum plus transfer risk assessment needed? |
| F04 | Houston workspace | Model inference service | Coded features and model input | Is training allowed, or inference only? |
| F05 | Quality review | Authorised partner recipient | Result, confidence information and audit reference | Who may receive the result and through which route? |
| F06 | Rights inbox | London and Houston search queues | Requester identity evidence and search terms | Which organisation must answer, and which systems must be searched? |
| F07 | All workspaces | Retention and deletion queue | Record ID, retention trigger and deletion evidence | When does the clock start and who approves deletion? |
| F08 | Model service | Monitoring log | Model version, drift signal and human override | Who can approve model change or stop use? |

## Data minimisation test

For every synthetic flow, ask:

1. Can the purpose be met without direct identifiers?
2. Can metadata fields be removed or generalised?
3. Can analysis stay in the UK?
4. Can Houston receive a smaller coded package?
5. Can retention be shorter?
6. Can access be limited to a named role and time window?
7. Can the output avoid revealing more health information than the recipient needs?

## Re-identification warning

A coded oncology record may still identify a person when combined with rare diagnosis details, dates, site information, genomic or biomarker features, images or partner keys. Treat coded records as personal data until a documented anonymity assessment proves otherwise.
