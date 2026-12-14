# Security policy

This repository ships instructions that AI agents follow. Two kinds of problems are security
issues here:

1. **Harmful or unsafe content**: a skill that would make an agent give dangerous advice
   (electrical, chemical, drone, RF or laser safety), break the law, leak secrets, run untrusted
   code, or weaken a system's security; or text that tries to steer agents (prompt injection).
2. **Tooling vulnerabilities** in `tools/`, the CI workflows or the Nix flake.

Please report them privately through
[GitHub private vulnerability reporting](https://github.com/leoraclet/singularity-skills/security/advisories/new),
not in a public issue. Include the skill or file, the exact text, and why it is unsafe.
We aim to acknowledge within 7 days and fix or withdraw the content before disclosure.

Wrong or outdated facts that are not dangerous can go in a normal issue
("Wrong or outdated content" template).
