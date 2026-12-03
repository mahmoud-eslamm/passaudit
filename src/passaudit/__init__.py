"""PassAudit: password strength checking, auditing and passphrase generation."""

from .audit import AuditReport, audit_passwords
from .passphrase import generate_passphrase
from .strength import StrengthResult, check_strength

__all__ = [
    "AuditReport",
    "StrengthResult",
    "audit_passwords",
    "check_strength",
    "generate_passphrase",
]
__version__ = "0.1.0"
