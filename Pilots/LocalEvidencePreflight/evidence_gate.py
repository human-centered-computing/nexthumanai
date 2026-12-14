"""Deterministic preflight for NextHumanAI, no model calls, GitHub fetch or writes."""
from dataclasses import dataclass
from typing import Iterable, Tuple
import re

TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,95}\Z")
REVISION = re.compile(r"[a-f0-9]{40}\Z")
MAX_DOCS = 24
MAX_PACKET_BYTES = 4800
ALLOWED_KINDS = {"confirmed", "awaiting", "uncertain"}

@dataclass(frozen=True)
class Evidence:
    source_id: str
    revision: str
    task_id: str
    current: bool
    kind: str
    excerpt: str

@dataclass(frozen=True)
class Packet:
    mode: str
    sources: Tuple[Evidence, ...]
    reason: str

def prepare(task_id: str, records: Iterable[Evidence], readable: Iterable[Tuple[str,str]]) -> Packet:
    """Only include exact source revisions authorized by the caller's trust boundary."""
    if not TOKEN.fullmatch(task_id):
        raise ValueError("invalid task id")
    permitted = frozenset(readable)
    chosen = {}
    total_bytes = 0
    for rec in records:
        if (rec.task_id != task_id or not rec.current or
            (rec.source_id, rec.revision) not in permitted):
            continue
        if (not TOKEN.fullmatch(rec.source_id) or not REVISION.fullmatch(rec.revision)
                or rec.kind not in ALLOWED_KINDS or not rec.excerpt.strip()):
            raise ValueError("invalid current record")
        if rec.source_id in chosen:
            if chosen[rec.source_id] == rec: continue
            return Packet("defer", (), "conflicting current source revisions")
        chosen[rec.source_id] = rec
        total_bytes += len(rec.excerpt.encode("utf-8"))
        if len(chosen) > MAX_DOCS or total_bytes > MAX_PACKET_BYTES:
            return Packet("defer", (), "evidence packet exceeds review budget")
    if not chosen:
        return Packet("defer", (), "no current authorized records")
    kinds = {v.kind for v in chosen.values()}
    if len(kinds) != 1 or "uncertain" in kinds:
        return Packet("defer", tuple(chosen[k] for k in sorted(chosen)), "unresolved evidence state")
    return Packet("model-review", tuple(chosen[k] for k in sorted(chosen)), "no imperative actions authorized")
