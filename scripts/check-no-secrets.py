#!/usr/bin/env python3
"""Fail if the tree contains Cardano/Midnight secrets or identifying material.

Checks:
  - Bech32-style Cardano payment and stake addresses
    (addr1, addr_test1, stake1, stake_test1) with a payload long enough
    to be a real address, not a prefix mention.
  - Midnight Bech32 prefixes that start with mn_ and carry a long payload.
  - 64-character hex strings that look like transaction hashes, unless they
    sit inside a fenced block whose info string is exactly public-example,
    or they are listed in the allowlist.
  - 12-, 15-, or 24-word sequences whose every word is in the BIP39 English
    wordlist.

Allowlist: scripts/secret-scan-allowlist.txt
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWLIST_PATH = Path(__file__).resolve().parent / "secret-scan-allowlist.txt"
WORDLIST_PATH = Path(__file__).resolve().parent / "bip39-english.txt"

SKIP_DIR_NAMES = {".git", ".github"}
# .github is scanned separately below; keep workflow files in scope.
SKIP_DIR_NAMES = {".git"}

TEXT_SUFFIXES = {
    ".md",
    ".txt",
    ".yml",
    ".yaml",
    ".json",
    ".toml",
    ".py",
    ".sh",
    ".cfg",
    ".ini",
    ".csv",
    "",
}

# Prefix mentions such as "addresses start with addr1" must not fail.
# Real Shelley payment addresses are much longer than these minima.
CARDANO_ADDR_RE = re.compile(
    r"\b(?:addr_test1|stake_test1|addr1|stake1)[0-9a-z]{50,}\b"
)
MIDNIGHT_ADDR_RE = re.compile(r"\bmn_[0-9a-z_]{20,}\b")
HEX64_RE = re.compile(r"\b[0-9a-fA-F]{64}\b")
FENCE_RE = re.compile(r"^```([^\n`]*)\n(.*?)^```", re.MULTILINE | re.DOTALL)
WORD_RE = re.compile(r"[A-Za-z]+")

MNEMONIC_LENGTHS = (24, 15, 12)


def load_allowlist() -> tuple[set[str], set[str], set[tuple[str, str]]]:
    skip_paths: set[str] = set()
    literals: set[str] = set()
    file_literals: set[tuple[str, str]] = set()
    if not ALLOWLIST_PATH.exists():
        return skip_paths, literals, file_literals
    for raw in ALLOWLIST_PATH.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("path:"):
            skip_paths.add(line[len("path:") :].strip())
        elif line.startswith("literal:"):
            literals.add(line[len("literal:") :].strip())
        elif line.startswith("file:"):
            rest = line[len("file:") :]
            path, _, value = rest.partition(":")
            file_literals.add((path.strip(), value.strip()))
        else:
            print(f"allowlist: unrecognized rule: {line}", file=sys.stderr)
            sys.exit(2)
    return skip_paths, literals, file_literals


def load_wordlist() -> set[str]:
    words = {
        line.strip().lower()
        for line in WORDLIST_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    if len(words) != 2048:
        print(f"BIP39 wordlist has {len(words)} words, expected 2048", file=sys.stderr)
        sys.exit(2)
    return words


def iter_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIR_NAMES for part in path.parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {
            "llms.txt",
            "AGENTS.md",
            "README.md",
            ".gitignore",
        }:
            continue
        files.append(path)
    return sorted(files)


def public_example_spans(text: str) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    for match in FENCE_RE.finditer(text):
        info = match.group(1).strip()
        if info == "public-example":
            spans.append((match.start(2), match.end(2)))
    return spans


def in_spans(index: int, spans: list[tuple[int, int]]) -> bool:
    return any(start <= index < end for start, end in spans)


def allowed(
    rel: str,
    value: str,
    skip_paths: set[str],
    literals: set[str],
    file_literals: set[tuple[str, str]],
) -> bool:
    if rel in skip_paths:
        return True
    if value in literals:
        return True
    if (rel, value) in file_literals:
        return True
    return False


def find_mnemonics(text: str, wordlist: set[str]) -> list[str]:
    """Flag a line that is only a 12/15/24-word BIP39 phrase.

    Prose can contain twelve dictionary words in a row. A recovery phrase
    is stored as its own line, so the check requires the whole line to be
    those words (optional numbering and commas allowed).
    """
    hits: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("```"):
            continue
        cleaned = re.sub(r"^\d+[\.\)]\s*", "", line)
        cleaned = cleaned.replace(",", " ")
        tokens = [m.group(0).lower() for m in WORD_RE.finditer(cleaned)]
        leftover = WORD_RE.sub("", cleaned).strip()
        if leftover:
            continue
        if len(tokens) in MNEMONIC_LENGTHS and all(word in wordlist for word in tokens):
            hits.append(" ".join(tokens))
    return hits


def main() -> int:
    skip_paths, literals, file_literals = load_allowlist()
    wordlist = load_wordlist()
    findings: list[str] = []

    for path in iter_files():
        rel = path.relative_to(ROOT).as_posix()
        if rel in skip_paths:
            continue
        # The wordlist itself is 2048 BIP39 words, one per line. Scanning it
        # as a mnemonic would always fail. It is not a recovery phrase.
        if rel == "scripts/bip39-english.txt":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        for regex, label in (
            (CARDANO_ADDR_RE, "cardano-address"),
            (MIDNIGHT_ADDR_RE, "midnight-address"),
        ):
            for match in regex.finditer(text):
                value = match.group(0)
                if allowed(rel, value, skip_paths, literals, file_literals):
                    continue
                findings.append(f"{rel}: {label}: {value[:12]}…")

        spans = public_example_spans(text)
        for match in HEX64_RE.finditer(text):
            value = match.group(0)
            if in_spans(match.start(), spans):
                continue
            if allowed(rel, value, skip_paths, literals, file_literals):
                continue
            findings.append(f"{rel}: hex64: {value[:8]}…")

        for phrase in find_mnemonics(text, wordlist):
            if allowed(rel, phrase, skip_paths, literals, file_literals):
                continue
            word_count = len(phrase.split())
            findings.append(f"{rel}: mnemonic-{word_count}")

    if findings:
        print("check-no-secrets: FAILED")
        for item in findings:
            print(f"  {item}")
        print(f"{len(findings)} finding(s). Remove the material or add a documented allowlist rule.")
        return 1

    print("check-no-secrets: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
