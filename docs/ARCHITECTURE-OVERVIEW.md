# Reference Architecture

```mermaid
flowchart TB
    U[User / Client] --> API[Application API]
    API --> AUTH[Identity and Policy]
    API --> ORCH[Workflow / Agent Orchestrator]
    ORCH --> DATA[Data and Retrieval Layer]
    ORCH --> MODEL[Model Gateway]
    DATA --> DB[(PostgreSQL)]
    DATA --> VDB[(Vector Store)]
    DATA --> OBJ[(Object Storage)]
    MODEL --> LOCAL[Local Inference]
    MODEL --> CLOUD[Optional Hosted Models]
    ORCH --> TOOLS[Approved Tools / External APIs]
    API --> OBS[Telemetry]
    ORCH --> OBS
    MODEL --> OBS
    OBS --> METRICS[Metrics, Logs, Traces]
    EVAL[Evaluation Pipeline] --> MODEL
    EVAL --> DATA
```

This is a conceptual reference, not a requirement that every project use every component. Each project must publish its own architecture and identify trust boundaries, data flows, and failure modes.
