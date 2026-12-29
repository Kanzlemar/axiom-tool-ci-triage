#!/usr/bin/env python3
import argparse, json, os, re, sys

def triage(log_text: str, max_chars: int = 1600) -> dict:
    txt = str(log_text or "")
    low = txt.lower()
    for mk in ("post job cleanup", "##[group]post run actions/checkout", "cleaning up orphan processes", "git config includeif.gitdir"):
        i = low.find(mk)
        if i > 0:
            txt, low = txt[:i], low[:i]
    excerpt = txt[-max_chars:].strip()
    for mk in ("FAILED ", "Traceback (most recent call last):", "AssertionError", "NameError", "ImportError", "##[error]"):
        i = txt.rfind(mk)
        if i != -1:
            s = max(0, i - 320)
            excerpt = txt[s:s + max_chars].strip()
            break
    lang = "python" if any(k in excerpt.lower() for k in (".py", "traceback", "pytest", "assertionerror")) else ("typescript" if any(k in excerpt.lower() for k in (".ts", "jest", "vitest")) else "general")
    return {"ok": True, "language": lang, "clean_excerpt": excerpt}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Zero-dependency CI log root-cause triage CLI")
    ap.add_argument("--log", required=True)
    args = ap.parse_args()
    print(json.dumps(triage(open(args.log, encoding="utf-8", errors="replace").read()), indent=2))
