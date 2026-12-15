"""General utility helpers."""
import secrets
import string
import struct
import hashlib


def rand_name(n=6):
    """Return a cryptographically secure random identifier."""
    return "".join(secrets.choice(string.ascii_lowercase + string.digits)
                   for _ in range(n))


def i2b(x):
    """Encode an integer as minimal big-endian bytes; zero becomes an empty byte string."""
    if x == 0:
        return b""
    return x.to_bytes((x.bit_length() + 7) // 8, "big")


def be32(n):
    return struct.pack(">I", n)


# ---------------------------------------------------------------------------
# Protocol-fidelity constant for CVE-2026-59309: BN_bn2bin encodes server
# secret S=0 as an empty byte string, making K=SHA1(b"") public. SHA-1 is part
# of the assessed Cyrus SASL SRP protocol, not a cryptographic choice made by
# this tool; replacing it would break protocol compatibility.
# ---------------------------------------------------------------------------
SHA1_EMPTY = hashlib.sha1(b"").digest()   # da39a3ee5e6b4b0d3255bfef95601890afd80709


def gen_user():
    """Generate a random assessment-account name."""
    return "pentest_" + rand_name(4)


def gen_password():
    """Generate a strong password that satisfies typical SSO complexity rules."""
    return rand_name(10) + "!Aa1" + rand_name(2)


def human_size(n):
    """Format a byte count as B, KB, MB, GB, or TB; return non-numeric values unchanged."""
    try:
        n = float(n)
    except (TypeError, ValueError):
        return str(n) if n else "?"
    for unit in ("B", "KB", "MB", "GB", "TB", "PB"):
        if abs(n) < 1024 or unit == "PB":
            return "%.1f %s" % (n, unit)
        n /= 1024.0


def stealth_user(prefix="vpxd-extension"):
    """Generate a vCenter-style assessment username: vpxd-extension-<8 hex characters>.
    The random suffix avoids collisions with built-in solution users."""
    return "%s-%s" % (prefix, secrets.token_hex(4))
