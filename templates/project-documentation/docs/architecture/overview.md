# Architecture overview

Owner: Architecture lead (`system-architect`). Approved by CTO (`architecture-advisor`) and the owner at Gate 2.

## Context

Who and what the system talks to.

```mermaid
flowchart LR
    user([User]) --> system[{{PROJECT_NAME}}]
```

## Style and why

State whether Hexagonal Architecture and DDD are applied and why. For a small project, say so and keep it simple.

## Bounded contexts or modules

## Layers

Domain, application, infrastructure; dependencies point inward.
