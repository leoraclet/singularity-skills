.DEFAULT_GOAL := help
PY ?= python3
DEST ?= $(HOME)/.claude/skills

.PHONY: help check validate index test triggers holdout links freshness report install

help: ## List targets
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-10s %s\n", $$1, $$2}'

check: validate test triggers ## Everything CI runs (offline)

validate: ## Check every SKILL.md against the contract
	$(PY) tools/skills.py validate

index: validate ## Regenerate INDEX.md and index.json
	$(PY) tools/skills.py index

test: ## Self-tests of the tooling
	$(PY) tools/skills.py test
	$(PY) tools/verify.py test

triggers: ## EN/FR trigger test on the dev set
	$(PY) tools/verify.py triggers

holdout: ## EN/FR trigger test on the holdout set (measure only, never tune on it)
	$(PY) tools/verify.py triggers --file evals/triggers/holdout.tsv

links: ## Check every link (network, uses gh for GitHub repos; cached 7 days)
	$(PY) tools/verify.py links

freshness: ## "verify current" markers and overdue audits
	$(PY) tools/verify.py freshness

report: ## Audit scores per category and open issues
	$(PY) tools/verify.py report

install: ## Symlink all skills into DEST (default ~/.claude/skills)
	$(PY) tools/skills.py install $(DEST)
