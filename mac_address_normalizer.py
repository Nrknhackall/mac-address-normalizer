"""Validate and reformat EUI-48/MAC address text."""

from __future__ import annotations

import argparse
import json
import re
import sys

_PLAIN = re.compile(r"^[0-9a-fA-F]{12}$")
_SEPARATED = re.compile(r"^[0-9a-fA-F]{2}(?::[0-9a-fA-F]{2}){5}$")
_HYPHENATED = re.compile(r"^[0-9a-fA-F]{2}(?:-[0-9a-fA-F]{2}){5}$")
_DOTTED = re.compile(r"^[0-9a-fA-F]{4}(?:\.[0-9a-fA-F]{4}){2}$")


def parse_address(value: str) -> bytes:
    text = value.strip()
    if _PLAIN.fullmatch(text):
        compact = text
    elif _SEPARATED.fullmatch(text) or _HYPHENATED.fullmatch(text):
        compact = text.replace(":", "").replace("-", "")
    elif _DOTTED.fullmatch(text):
        compact = text.replace(".", "")
    else:
        raise ValueError("expected 12 hex digits as plain, colon, hyphen, or three dotted groups")
    return bytes.fromhex(compact)


def format_address(address: bytes, style: str = "colon") -> str:
    if len(address) != 6:
        raise ValueError("EUI-48 address must contain exactly 6 bytes")
    raw = address.hex().upper()
    if style == "plain":
        return raw
    if style == "colon":
        return ":".join(raw[i:i + 2] for i in range(0, 12, 2))
    if style == "hyphen":
        return "-".join(raw[i:i + 2] for i in range(0, 12, 2))
    if style == "dot":
        return ".".join(raw[i:i + 4] for i in range(0, 12, 4))
    raise ValueError(f"unsupported output style: {style}")


def details(address: bytes) -> dict:
    first = address[0]
    return {
        "multicast": bool(first & 1),
        "locally_administered": bool(first & 2),
        "all_zero": not any(address),
        "broadcast": address == b"\xff" * 6,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Validate and normalize a 48-bit MAC/EUI-48 address.")
    parser.add_argument("address", help="plain, colon, hyphen, or Cisco dotted hexadecimal form")
    parser.add_argument("--format", choices=("colon", "hyphen", "dot", "plain"), default="colon")
    args = parser.parse_args(argv)
    try:
        address = parse_address(args.address)
    except ValueError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 2
    print(json.dumps({"ok": True, "normalized": format_address(address, args.format), **details(address)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
