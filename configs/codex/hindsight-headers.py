import json
import os
from pathlib import Path
import stat


def authorization_header(path):
    try:
        flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
        with os.fdopen(os.open(path, flags), encoding="ascii") as handle:
            info = os.fstat(handle.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
                raise SystemExit("Hindsight token file must be an owner-only regular file.")
            raw_token = handle.read(4097)
    except (OSError, UnicodeError):
        raise SystemExit("Hindsight token file is missing or unreadable.") from None

    token = raw_token.strip()
    if not token or len(raw_token) > 4096 or any(not char.isprintable() or char.isspace() for char in token):
        raise SystemExit("Hindsight token file must contain one raw token.")

    return {"Authorization": f"Bearer {token}"}


if __name__ == "__main__":
    token_path = Path.home() / ".config/secrets/hindsight-token"
    print(json.dumps(authorization_header(token_path)))
