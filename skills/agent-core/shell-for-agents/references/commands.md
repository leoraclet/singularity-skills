# Command Reference for Agents

Non-interactive, output-bounded forms of common commands. Check tool versions when a flag
fails (`cmd --version`, `tldr cmd`, `cmd --help | head -50`).

## Contents

- Search
- Read and edit files
- Data wrangling
- Git and GitHub
- Processes and system
- Network
- Build and test
- Package managers
- Containers and Kubernetes

## Search

```bash
rg -n 'pat' -t py                 # typed search; -F literal, -w word, -i case-insensitive
rg -l 'pat' / rg -c 'pat'         # files only / counts per file
rg -C3 'pat'                      # context; -U multiline: rg -U 'foo\(\s*\n\s*bar'
rg --hidden -uu 'pat'             # include ignored/hidden (.env, dist/, node_modules/)
rg --files -g '*.tsx'             # list files; or fd -e tsx (fdfind on Debian)
git grep -n 'pat'                 # tracked files, always available with git
ast-grep run -p 'foo($A)' -l ts   # structural search
```

## Read and edit files

```bash
sed -n '120,180p' file            # read a slice; head/tail for ends
cat > file <<'EOF'                # write literally (quoted heredoc = no expansion)
...
EOF
rg -l0 'old' | xargs -0 sed -i 's/old/new/g'   # bulk replace (GNU sed); verify with git diff --stat
perl -pi -e 's/old/new/g' file    # portable in-place edit
sd -F 'old' 'new' file            # literal replace
ast-grep run -p 'old($A)' -r 'new($A)' -l py -U   # structural rewrite
```

## Data wrangling

```bash
jq -r '.items[] | [.name,.status] | @tsv' f.json   # tabular extraction
jq -c '.[]'                       # one object per line
jq -c 'paths | join(".")'         # discover the shape (jq ≥1.6; on 1.5 add map(tostring))
yq -i '.spec.replicas = 3' f.yaml # mikefarah yq v4
mlr --icsv --opprint head -n 5 f.csv ; mlr --c2j cat f.csv
duckdb -c "select status, count(*) from 'f.csv' group by 1"
sort | uniq -c | sort -rn | head  # frequency table
awk -F, '{s+=$3} END{print s}' f.csv
comm -23 <(sort a) <(sort b)      # lines only in a; -3 = symmetric difference
find . -name '*.log' -print0 | xargs -0 -P8 -n50 gzip
```

## Git and GitHub

```bash
git status -sb ; git status --porcelain=v1
git log --oneline -n 20 ; git log -S'symbol' --oneline ; git log -L :func:file
git diff --stat ; git diff --name-only main...HEAD ; git show REF:path
git blame -L 40,60 file
git commit -m "msg" ; git merge --no-edit ; GIT_EDITOR=true git rebase --continue
GIT_SEQUENCE_EDITOR="sed -i '2,\$s/^pick/fixup/'" git rebase -i HEAD~3   # scripted, no editor
git bisect start BAD GOOD && git bisect run ./test.sh
git worktree add ../wt branch     # isolated parallel checkout
git clone --depth 1 --filter=blob:none URL
gh pr view N --json title,files,statusCheckRollup --jq '.statusCheckRollup[].conclusion'
gh pr diff N --name-only ; gh pr checks N --watch --fail-fast
gh run view ID --log-failed ; gh run watch ID --exit-status
gh api --paginate --slurp repos/O/R/issues
```

## Processes and system

```bash
pgrep -af name ; kill PID         # avoid pkill -f (can match your own shell)
top -bn1 | head -20 ; ps aux --sort=-%mem | head
systemctl status svc --no-pager -l ; journalctl -u svc --no-pager -n 100 --since '10 min ago'
timeout 30 strace -f -p PID -o "$SCRATCH/strace.txt"
gdb -p PID -batch -ex 'thread apply all bt' ; py-spy dump --pid PID
df -h ; du -xh --max-depth=1 . | sort -h | tail
```

## Network

```bash
curl -fsS --max-time 10 --retry 3 -o /dev/null -w '%{http_code}\n' URL
ss -tlnp ; lsof -iTCP:8080 -sTCP:LISTEN
nc -vz host 443 ; dig +short name ; getent hosts name
```

See `network-debugging` for DNS/TLS/HTTP diagnosis.

## Build and test

```bash
pytest -x -q --tb=short tests/test_x.py::test_y ; pytest --lf ; pytest -k 'expr'
go test ./pkg/... -run '^TestX$' -count=1
cargo test -q name ; cargo build -q --message-format short
npx vitest run ; npx jest --ci ; npm test -- --watch=false
mvn -B -ntp -q verify ; gradle --console=plain -q test
tofu plan -input=false -no-color ; terraform plan -input=false -no-color
make -j"$(nproc)" 2>&1 | tail -40
```

## Package managers

```bash
sudo -n env DEBIAN_FRONTEND=noninteractive apt-get install -yq --no-install-recommends pkg  # sudo drops exported vars
npm ci --no-audit --no-fund --loglevel=error ; pnpm install --frozen-lockfile ; yarn install --immutable
uv sync --locked ; uv run cmd ; pip install -q --no-input --disable-pip-version-check pkg
HOMEBREW_NO_AUTO_UPDATE=1 brew install pkg ; conda install -y pkg
```

## Containers and Kubernetes

```bash
docker build --progress=plain -t img . ; docker run --rm img cmd   # no -it
docker logs --tail 100 --since 10m c ; docker inspect -f '{{.State.ExitCode}} {{.State.OOMKilled}}' c
docker compose up -d --wait --wait-timeout 120 ; docker compose logs --tail 100 svc
kubectl get pods -o wide ; kubectl logs pod --tail=100 --previous
kubectl get deploy x -o jsonpath='{.status.readyReplicas}'
kubectl rollout status deploy/x --timeout=120s ; kubectl exec pod -- cmd   # no -it
```
