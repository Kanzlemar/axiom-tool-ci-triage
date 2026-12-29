# axiom-tool-ci-triage

Zero-dependency deterministic CI log root-cause triage CLI. Strips GitHub Actions post-job cleanup noise and extracts the exact failing traceback, language, and root-cause excerpt.

## Quick Start
```bash
python3 ci_triage.py --log failed_job.log
```

## Hosted Pay-Per-Call API (x402 on Solana)
- Catalog: https://axiom-node-2-production.up.railway.app/x402/catalog
- Discovery: https://axiom-node-2-production.up.railway.app/.well-known/x402
- Endpoint: `POST https://axiom-node-2-production.up.railway.app/x402/ci-log-triage` ($0.01 USDC/call)
