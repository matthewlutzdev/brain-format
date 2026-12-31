"""Reads and writes .brain files. One file, nothing to install. Python 3.10 or later.

    from brain import Brain
    b = Brain.read("my.brain")
    b.remember("Otto has four disks")
    b.attach("gate.jpg", "Our garden gate")
    b.write("my.brain")

Or: python brain.py my.brain"""
from __future__ import annotations

import base64
import hashlib
import io
import json
import mimetypes
import os
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

FORMAT, READS = "recap.brain/2", ("recap.brain/1", "recap.brain/2")
MOST = 512 << 20            # bytes that one part may unpack to


class Brain:
    def __init__(self, data: dict | None = None, inside: dict[str, bytes] | None = None):
        self.data = data or {"$schema": "https://recapmemory.com/brain.schema.json", "format": FORMAT, "made_by": "brain.py", "created_at": _now(), "memories": []}
        self.inside = inside or {}

    @classmethod
    def read(cls, path) -> "Brain":
        raw, inside = Path(path).read_bytes(), {}
        if raw[:2] == b"PK":
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                raw = _part(z, "brain.json")
                data = json.loads(raw)
                for f in data.get("files") or []:             # only what brain.json names, and only under files/
                    p = f.get("path")
                    if p and p.startswith("files/") and ".." not in p.split("/") and "\\" not in p:
                        inside[p] = _part(z, p)
        else:
            data = json.loads(raw.decode("utf-8-sig"))
        if not isinstance(data, dict) or data.get("format") not in READS or not isinstance(data.get("memories"), list):
            raise ValueError(f"{path} is not a .brain file that this program can read")
        return cls(data, inside)

    @property
    def memories(self) -> list[dict]:
        """Always as objects. A sentence alone becomes {"content": sentence}."""
        return [{"content": m} if isinstance(m, str) else m for m in self.data["memories"]]

    def remember(self, content: str, **more) -> dict:
        m = {"content": content, "date": _now(), **more}
        self.data["memories"].append(m)
        return m

    def attach(self, path, alt: str, **more) -> dict:
        """A picture or file. `alt` says what it shows, for an AI that cannot see it."""
        path = Path(path)
        raw = path.read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        f = {"id": sha[:16], "name": path.name, "type": mimetypes.guess_type(path.name)[0] or "application/octet-stream", "path": f"files/{sha[:16]}{path.suffix.lower()}", "size": len(raw), "sha256": sha, "alt": alt, "date": _now(), **more}
        if not any(x.get("id") == f["id"] for x in self.data.setdefault("files", [])):
            self.data["files"].append(f)
            self.inside[f["path"]] = raw
        return f

    def file(self, id: str) -> bytes | None:
        """The bytes of a file, or None if it is only a link."""
        f = next(x for x in self.data.get("files") or [] if x.get("id") == id)
        raw = self.inside.get(f.get("path", "")) or (base64.b64decode(f["data"]) if f.get("data") else None)
        if raw is not None and f.get("sha256") and hashlib.sha256(raw).hexdigest() != f["sha256"]:
            raise ValueError(f"{id} is damaged")
        return raw

    def write(self, path) -> None:
        """Plain JSON, or a ZIP if there are files. The old file stays until the new one is complete."""
        self.data["format"] = FORMAT
        text = (json.dumps(self.data, ensure_ascii=False, indent=1) + "\n").encode()
        new = Path(f"{path}.new")
        with os.fdopen(os.open(new, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "wb") as out:
            if not self.inside:
                out.write(text)
            else:
                with zipfile.ZipFile(out, "w") as z:
                    z.writestr("brain.json", text, zipfile.ZIP_DEFLATED)
                    for name, raw in self.inside.items():
                        z.writestr(name, raw)
        os.replace(new, path)


def _part(z: zipfile.ZipFile, name: str) -> bytes:
    if z.getinfo(name).file_size > MOST:
        raise ValueError(f"{name} is too large")
    return z.read(name)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


if __name__ == "__main__":
    for path in sys.argv[1:]:
        b = Brain.read(path)
        chats = b.data.get("conversations") or []
        print(f"{path}: {len(b.memories)} memories, {len(chats)} chats, {len(b.data.get('files') or [])} files")
