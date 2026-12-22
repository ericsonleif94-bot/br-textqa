import hashlib
import unicodedata
from dataclasses import dataclass
from typing import Dict, List, Optional


def normalize_nfc(text: str) -> str:
    """Normaliza string para Unicode NFC (regra-base F0-01)."""
    return unicodedata.normalize("NFC", text)


def sha256_text(text: str) -> str:
    """Gera hash SHA-256 determinístico para rastreabilidade (F0-03)."""
    return hashlib.sha256(normalize_nfc(text).encode("utf-8")).hexdigest()


@dataclass
class SpanCheckResult:
    valid: bool
    normalized_text: str
    extracted_span: str
    start: int
    end: int


def check_span(text: str, start: int, end: int) -> SpanCheckResult:
    """Valida índices de span sempre na string NFC original."""
    nfc = normalize_nfc(text)
    if start < 0 or end > len(nfc) or start >= end:
        return SpanCheckResult(False, nfc, "", start, end)
    return SpanCheckResult(True, nfc, nfc[start:end], start, end)


def audit_decision(
    has_critical_or_major: bool,
    system_output: str,
    schema_valid: bool = True,
) -> Dict[str, object]:
    """
    Classifica a decisão conforme a matriz F0-04 (AUD-*).
    system_output esperado: 'approve', 'ERROR' ou 'ATTENTION'.
    """
    if not schema_valid:
        return {
            "code": "AUD-BLK-01",
            "action": "BLOCKED",
            "in_false_green_denominator": False,
        }

    out = system_output.strip().lower()
    if has_critical_or_major:
        if out == "approve":
            return {
                "code": "AUD-FV-01",
                "action": "FALSE_GREEN",
                "in_false_green_denominator": True,
            }
        return {
            "code": "AUD-OK-01",
            "action": "ESCALATED_CORRECTLY",
            "in_false_green_denominator": True,
        }

    if out == "approve":
        return {
            "code": "AUD-OK-02",
            "action": "APPROVED_CORRECTLY",
            "in_false_green_denominator": False,
        }

    return {
        "code": "AUD-FR-01",
        "action": "FALSE_RED",
        "in_false_green_denominator": False,
    }


def evaluate_batch(records: List[Dict[str, object]]) -> Dict[str, object]:
    """Calcula resumo de auditoria e taxa de Falso Verde de um lote."""
    counts: Dict[str, int] = {
        "AUD-FV-01": 0,
        "AUD-OK-01": 0,
        "AUD-FR-01": 0,
        "AUD-OK-02": 0,
        "AUD-BLK-01": 0,
    }
    fg_denom = 0
    for rec in records:
        res = audit_decision(
            has_critical_or_major=bool(rec.get("has_critical_or_major", False)),
            system_output=str(rec.get("system_output", "")),
            schema_valid=bool(rec.get("schema_valid", True)),
        )
        code = str(res["code"])
        counts[code] += 1
        if res["in_false_green_denominator"]:
            fg_denom += 1

    fg_rate: Optional[float] = None
    if fg_denom > 0:
        fg_rate = counts["AUD-FV-01"] / fg_denom

    return {
        "counts": counts,
        "false_green_denominator": fg_denom,
        "false_green_rate": fg_rate,
    }
