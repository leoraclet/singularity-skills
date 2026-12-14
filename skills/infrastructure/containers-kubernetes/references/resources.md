# Containers and Kubernetes: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Docker: building best practices](https://docs.docker.com/build/building/best-practices/) — multi-stage, cache order, non-root, secrets mounts.
- [Docker Compose docs](https://docs.docker.com/compose/) — healthchecks, `depends_on` conditions, `watch`, env files.
- [Kubernetes docs](https://kubernetes.io/docs/) — probes, resources, PDBs, security context, NetworkPolicy.
- [kubectl quick reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/) — the official cheat sheet.
- [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/) — baseline vs. restricted profiles.
- [Gateway API](https://gateway-api.sigs.k8s.io/) — successor to Ingress; implementations list and migration guides.
- [Ingress NGINX retirement notice](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/) — March 2026 end of maintenance and migration advice.
- [Kubernetes deprecated API migration guide](https://kubernetes.io/docs/reference/using-api/deprecation-guide/) and [version skew policy](https://kubernetes.io/releases/version-skew-policy/) — what to check before an upgrade.
- [Sidecar containers](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/) and [in-place resize](https://kubernetes.io/docs/tasks/configure-pod-container/resize-container-resources/) — native sidecars, resizing without restart.
- [Kubernetes releases](https://kubernetes.io/releases/) and [The Shift to cgroup v2 (Oct 2026)](https://kubernetes.io/blog/2026/10/06/kubernetes-cgroups-v2-shift/) — supported minors (1.37/1.36/1.35 as of Nov 2026); `failCgroupV1` defaults to true since 1.35.
- [Helm docs](https://helm.sh/docs/) — chart structure, templating, upgrades and rollbacks.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Dockerfile lint | [hadolint](https://github.com/hadolint/hadolint) | GPL-3; best-practice and shellcheck rules |
| Image and config scan | [Trivy](https://trivy.dev/) | Apache-2.0; CVEs, misconfigs, secrets |
| Image layer inspection | [dive](https://github.com/wagoodman/dive) | MIT; find what bloats an image |
| Minimal base images | [distroless](https://github.com/GoogleContainerTools/distroless) | Apache-2.0; no shell, few CVEs |
| Manifest schema validation | [kubeconform](https://github.com/yannh/kubeconform) | Apache-2.0; offline, CRD schemas |
| Manifest best-practice lint | [KubeLinter](https://docs.kubelinter.io/) | Apache-2.0; probes, limits, security context |
| Deprecated API detection | [Pluto](https://github.com/FairwindsOps/pluto), [kubent](https://github.com/doitintl/kube-no-trouble) | Apache-2.0 / MIT; run before cluster upgrades |
| Admission policy | [Kyverno](https://kyverno.io/) | Apache-2.0; YAML policies; OPA Gatekeeper as Rego alternative |
| Secrets from external stores | [External Secrets Operator](https://external-secrets.io/), [SOPS](https://getsops.io/) | Apache-2.0 / MPL-2.0 |
| Local clusters | [kind](https://kind.sigs.k8s.io/) | Apache-2.0; CI and local testing |
| Terminal cluster UI | [k9s](https://k9scli.io/) | Apache-2.0; fast pod/log/event navigation |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Pods, logs, events, resources, Helm | [kubernetes-mcp-server](https://github.com/containers/kubernetes-mcp-server) | Community (containers org, Red Hat), Apache-2.0; native Go, no kubectl needed; `read_only` config; use a read-only ServiceAccount |
| Same, via kubectl | [mcp-server-kubernetes](https://github.com/Flux159/mcp-server-kubernetes) | Community, MIT; wraps kubectl and Helm; stdio |

Trivy and hadolint: run the CLIs; the official trivy-mcp has not been updated since Dec 2025.

## Learning (books, courses, guides)
- [Learnk8s: troubleshooting deployments flowchart](https://learnk8s.io/troubleshooting-deployments) — visual path from Pending/CrashLoop to cause.
- [Kubernetes the Hard Way](https://github.com/kelseyhightower/kubernetes-the-hard-way) — understand the control plane by building it (stable, low activity; check its pinned Kubernetes version).
- NSA/CISA *Kubernetes Hardening Guide* — security baseline for clusters (search on nsa.gov or cisa.gov).

## Communities / where experts answer
- [Kubernetes Slack](https://slack.k8s.io/) and [Kubernetes Discuss](https://discuss.kubernetes.io/) — official community channels.
- [Docker Community Forums](https://forums.docker.com/) — Docker Engine and Compose questions.
