import re

_NAME_RE = re.compile(r"^[\w \-]{1,80}$")


def is_valid_name(name: str) -> bool:
    return bool(_NAME_RE.match(name or ""))
