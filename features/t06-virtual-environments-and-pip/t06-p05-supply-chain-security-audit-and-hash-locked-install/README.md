# Supply-Chain Security Audit and Hash-Locked Install

## Problem Overview

A security review requires proving that every package deployed to production is:
1. Free of known CVEs (audited with `pip-audit`).
2. Verified against SHA-256 hashes at install time (`pip install --require-hashes`) so tampered packages are rejected.

## Workflow Commands

```powershell
# 1. Audit dependencies for known vulnerabilities
pip-audit -r requirements.txt

# 2. After upgrading any vulnerable package, generate a hash-locked file
uv pip compile --generate-hashes requirements.txt -o requirements.lock

# 3. Install strictly with hash verification
pip install --require-hashes -r requirements.lock
```

### Sample Output

```text
Found 1 known vulnerability in 1 package   # before upgrade
No known vulnerabilities found             # after upgrade
Successfully installed ...                 # hash-checked install
```

## CI Integration

`audit_workflow.yml` defines a GitHub Actions job that runs `pip-audit -r requirements.txt` on every push and pull request and fails the build if any known vulnerability is detected.

## Verification Script

```powershell
uv run python features\t06-virtual-environments-and-pip\t06-p05-supply-chain-security-audit-and-hash-locked-install\verify_lock.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t06-virtual-environments-and-pip\t06-p05-supply-chain-security-audit-and-hash-locked-install
uv run mypy features\t06-virtual-environments-and-pip\t06-p05-supply-chain-security-audit-and-hash-locked-install\verify_lock.py
```

## Industry Relevance

Supply-chain attacks target package registries. Hash-locked installs and automated `pip-audit` checks in CI are standard security controls in production Python teams.
