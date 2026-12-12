# Docker — skill-track order draft (validation sample)

**Source:** live `roadmap.sh/api/v1-official-roadmap/docker` (graph + layout).
**Why this track:** it is a skill track, not a role track, so the order should be a short focused sequence rather than a full career path.

**Stats:** 57 content boxes, 29 content-to-content edges, 10 solid edges, no loops.

**Reading rule used here:** solid arrow first → vertical position second → side lanes are branches, not a left-to-right sequence.

---

## Stage 1 — What Docker is

1. **Introduction**
   - What are Containers?
   - Why do we need Containers?
   - Bare Metal vs VMs vs Containers
   - Docker and OCI
2. **Underlying Technologies**
   - Namespaces
   - cgroups
   - Union Filesystems

### Background side lane — sits beside Underlying Technologies

This lane has **no arrows** into the main path. It is background knowledge on the left side of the page, not part of Installation / Setup.

**Linux Fundamentals**
- Package Managers
- Users / Groups Permissions
- Shell Commands
- Shell Scripting

**Web Development**
- Programming Languages
- Application Architecture

> It is not a numbered step in the Docker path.

---

## Stage 2 — Install and first look

3. **Installation / Setup**
   - Docker Desktop (Win/Mac/Linux)
   - Docker Engine ( Linux )
   - Page note beside these two: "Just get the basic idea of these"
4. **Basics of Docker**

---

## Stage 3 — Data and images

5. **Data Persistence**
   - Ephemeral Container Filesystem
   - Volume Mounts
   - Bind Mounts
6. **Using 3rd Party Container Images**
   - Databases
   - Command Line Utilities
7. **Building Container Images**
   - Dockerfiles
   - Efficient Layer Caching
   - Image Size and Security

---

## Stage 4 — Share and run

8. **Container Registries**
   - DockerHub
   - Others (ghcr, ecr, gcr, acr, etc)
   - Image Tagging Best Practices
9. **Running Containers**
   - Runtime Configuration Options
   - docker compose *(content title: "Docker Compose")*
   - docker run *(content title: "Running Containers" — a second, separate lesson with the same title)*

---

## Stage 5 — Security, CLI, networking

10. **Container Security**
    - Image Security
    - Runtime Security
11. **Docker CLI**
    - Images
    - Containers
    - Volumes
    - Networks
12. **Networking**

---

## Stage 6 — Day-to-day work and deployment

13. **Developer Experience**
    - Hot Reloading
    - Debuggers
    - Tests
    - Continuous Integration
14. **Deploying Containers**
    - Nomad
    - Docker Swarm
    - Kubernetes
    - PaaS Options

---

## Links, not lessons

These are buttons to other roadmaps or courses on the page:

- Docker Beginner to Pro (course link)
- Cloud Computing
- Kubernetes
- DevOps
- roadmap.sh

They should stay as "go deeper" links, not become steps in the Docker order.

---

## Answers used

1. **Background lane grouping** — ✅ Yes: **Linux Fundamentals** covers Package Managers, Users / Groups Permissions, Shell Commands, Shell Scripting. **Web Development** covers Programming Languages + Application Architecture.
2. **Container Security vs Docker CLI** — ✅ Yes: **Container Security first, then Docker CLI**. The solid arrow wins over the side-by-side layout.

No open questions on the Docker order.
