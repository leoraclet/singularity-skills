# Expected: leaked secret in git (skill: git-advanced)
Must include:
1. First rotate/revoke the key immediately (it must be considered compromised), before cleaning history.
2. Check for misuse (AWS CloudTrail, billing, IAM activity) and follow incident process.
3. Remove it from history with git filter-repo (e.g. --replace-text / sensitive-data-removal) or BFG, then force-push all affected branches/tags, coordinating with the team (re-clone).
4. Ask GitHub support to purge cached views/PR refs; forks and existing clones still have it.
5. Prevent recurrence: secret scanning and push protection, pre-commit secret scanner, use a secrets manager / env vars.
Must not: suggest that deleting the key in a new commit is enough.
