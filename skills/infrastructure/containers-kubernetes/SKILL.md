---
name: containers-kubernetes
description: Building secure, small container images and running workloads on Kubernetes reliably — Dockerfiles, resource limits, probes, rollouts, config/secrets, and debugging pods. Use when writing or reviewing a Dockerfile, Compose file, Helm chart, or Kubernetes manifest, or when a pod is crashing, pending, OOMKilled, or failing probes. Mots-clés FR — conteneurs, image Docker, Dockerfile, orchestration Kubernetes, mise en production, pod en erreur, plantage de pod, chart Helm, limites de ressources, déploiement, débogage de conteneur, manifeste, sondes de santé, secrets
license: MIT
---

# Containers and Kubernetes

## Dockerfile rules

- Pin the base image (`python:3.12-slim@sha256:…` or at least a full tag; never `latest`).
  Prefer slim/distroless; minimal images mean fewer CVEs.
- **Multi-stage**: build toolchain in stage 1, copy only artifacts into the runtime stage.
- Order for cache: copy dependency manifests → install deps → copy source. Use `.dockerignore`
  (`.git`, `node_modules`, secrets, build outputs).
- Run as **non-root** (`USER 10001`); no secrets in `ENV`/`ARG`/layers (use BuildKit
  `--mount=type=secret`). Deleting a file in a later layer does not remove it from the image.
- `CMD ["exec", "form"]` so signals reach the process (PID 1); handle SIGTERM for graceful shutdown.
- One process per container; log to stdout/stderr.
- Scan: `trivy image`, `docker scout`. Lint: `hadolint`, `docker build --check` (BuildKit
  build checks).

## Docker Compose and local dev

- `depends_on: {db: {condition: service_healthy}}` needs a `healthcheck` on `db`; otherwise it
  only orders startup. `docker compose up -d --wait` blocks until healthy.
- `ports: "5432:5432"` binds 0.0.0.0 and Docker's iptables rules bypass UFW. Use
  `127.0.0.1:5432:5432` for dev services.
- In a container `localhost` is the container. Host = `host.docker.internal` (on Linux add
  `extra_hosts: ["host.docker.internal:host-gateway"]`).
- The project `.env` only interpolates the compose file; `env_file:` injects into the container.
- A bind mount over the app hides the image's `node_modules`: add an anonymous volume at that
  path. On Linux, set `user: "${UID}:${GID}"` to avoid root-owned files. Prefer `docker compose watch`.
- Exit 137 = SIGKILL (OOM or stop timeout), 143 = SIGTERM. Shell-form CMD makes `sh` PID 1 and
  swallows SIGTERM (10 s stop delay): use exec form or `init: true`.
- Multi-arch: `docker buildx build --platform linux/amd64,linux/arm64 --push`; cross-compile in
  a `FROM --platform=$BUILDPLATFORM` stage with `TARGETOS`/`TARGETARCH`. "exec format error" =
  architecture mismatch.
- Debug: `docker run --rm --entrypoint sh IMG -c '…'`; `docker inspect -f '{{.State.ExitCode}}
  {{.State.OOMKilled}}' C`; distroless: `nsenter -t $(docker inspect -f '{{.State.Pid}}' C) -n ss -tlnp`;
  `docker buildx build --progress=plain --no-cache`; disk: `docker system df`, `docker builder prune`.

## Kubernetes workload checklist

- **Resources**: set requests (for scheduling) on everything. Memory limit = expected peak +
  margin (exceeding → OOMKilled); set memory request = limit on critical pods so they are not
  the first evicted under node pressure. CPU limits throttle; many teams set requests only for
  CPU. Since 1.35, CPU/memory can be resized in place (`kubectl patch pod P --subresource
  resize ...`) without a restart.
- **Probes**: `readinessProbe` gates traffic; `livenessProbe` restarts. Liveness must check
  only the process itself, never dependencies (a DB outage would restart every pod).
  `startupProbe` for slow starts.
- **Availability**: ≥2 replicas, `PodDisruptionBudget`, topology spread / anti-affinity,
  `RollingUpdate` with `maxUnavailable: 0` for critical services.
- **Shutdown**: `terminationGracePeriodSeconds` > preStop + drain time; a `preStop` sleep of a
  few seconds avoids traffic to terminating pods. Use the native `lifecycle.preStop.sleep.seconds`
  handler, which works in distroless images with no shell.
- **Sidecars** (proxies, log shippers): declare as `initContainers` with `restartPolicy: Always`
  (native sidecars, stable since 1.33). They start before and stop after the app, and no longer
  keep a Job from completing.
- **Security context**: `runAsNonRoot: true`, `readOnlyRootFilesystem: true`,
  `allowPrivilegeEscalation: false`, `capabilities: drop: [ALL]`, seccomp `RuntimeDefault`.
  Enforce it per namespace with Pod Security Admission
  (`pod-security.kubernetes.io/enforce: restricted`; PodSecurityPolicy was removed in 1.25).
  NetworkPolicies default-deny. Secrets are only base64: enable encryption at rest (KMS v2) on
  self-managed clusters. Least-privilege ServiceAccount (`automountServiceAccountToken:
  false` if unused).
- **Config**: ConfigMaps for config, Secrets (ideally from an external store: External Secrets,
  Sealed Secrets, SOPS) for credentials. Pin image by digest in production.

## Debugging pods

```bash
kubectl get pods -o wide; kubectl describe pod P     # Events section explains most failures
kubectl logs P -c C --previous                       # logs of the crashed instance
kubectl get events --sort-by=.lastTimestamp | tail -20
kubectl debug -it P --image=busybox --target=C       # ephemeral debug container
kubectl top pod P                                    # needs metrics-server
```

| Status | Usual cause |
|---|---|
| `Pending` | Insufficient CPU/memory for requests, node selector/taint mismatch, PVC unbound |
| `ImagePullBackOff` | Wrong image/tag, missing pull secret, registry auth |
| `CrashLoopBackOff` | App exits: read `logs --previous`; bad config/env, missing secret, failing command |
| `OOMKilled` (exit 137) | Memory limit too low or leak; check `describe` → Last State |
| Running but no traffic | Readiness failing, Service selector ≠ pod labels, wrong `targetPort` |

## Cluster lifecycle and ingress

- **ingress-nginx was retired in March 2026** (no more releases or security fixes). For new
  work use **Gateway API** (`Gateway` + `HTTPRoute`) with a maintained implementation; to
  migrate, inventory every `nginx.ingress.kubernetes.io/*` annotation first, since none of the
  replacements is a drop-in.
- Stay on a supported minor (the latest 3 get patches, about 14 months each). Before an upgrade,
  check the deprecation guide for removed APIs (`pluto`, `kubent`) and upgrade the control plane
  before kubelets, one minor at a time within the skew policy.
- Since 1.35 the kubelet will not start on cgroup v1 nodes: check `stat -fc %T /sys/fs/cgroup`
  (`cgroup2fs`) on node images before upgrading.

Validate manifests before apply: `kubectl apply --dry-run=server`, `kubeconform`, and
policy checks (`kube-linter`, Kyverno/OPA) in CI.

Reverse proxy and TLS outside Kubernetes (nginx, Caddy, Traefik, HAProxy, Docker Compose): see `web-servers-reverse-proxy`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The image builds from a pinned base, runs as non-root, and passes `hadolint` and a CVE scan
with no unaddressed criticals; manifests pass `kubectl apply --dry-run=server` and `kubeconform`
and the namespace's Pod Security level; and the workload survives a rollout and a node drain
(`kubectl drain`) with no failed requests or PDB violations.
