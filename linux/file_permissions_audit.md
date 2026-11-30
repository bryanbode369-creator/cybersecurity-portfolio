# Linux File Permissions Audit

**Goal:** Enforce least privilege on a project directory.

## 1. Inspect permissions
```bash
ls -la /home/researcher2/projects
```
Permissions read as `type | owner | group | other`, e.g. `-rw-rw-rw-`.

## 2. Find overly permissive files
```bash
find /home/researcher2/projects -perm -o+w
```

## 3. Fix them
```bash
chmod o-w project_k.txt        # remove write for others
chmod g-w project_m.txt        # remove write for group
chmod 600 .project_x.txt       # owner read/write only (hidden sensitive file)
chmod u+x,g+x script.sh        # allow owner and group to execute
```

## 4. Findings
| File | Issue | Fix |
|---|---|---|
| project_k.txt | World-writable | `chmod o-w` |
| .project_x.txt | Hidden file readable by group and others | `chmod 600` |
| drafts/ | Others could access directory | `chmod o-rwx drafts` |

**Principle applied:** least privilege, so users get only the access they need.
