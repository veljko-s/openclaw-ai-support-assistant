#!/usr/bin/env python3
'''Check SQLite files in a separately restored OpenClaw state tree.
Do not use this script against live databases. Run as the restoration owner.
This revised standalone version prints status only, not database contents.
'''
import argparse
import sqlite3
from pathlib import Path
from contextlib import closing

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("restored_state", type=Path)
    args = parser.parse_args()
    root = args.restored_state.resolve()
    if not root.is_dir():
        parser.error("Restored state directory not found")
    # Guard against the observed live state location; caller must also verify
    # that any other supplied directory is a genuinely offline restored copy.
    live = Path("/opt/openclaw/.openclaw").resolve()
    if root == live or root.is_relative_to(live):
        parser.error("Refusing the known live OpenClaw state tree")
    paths = sorted(root.rglob("*.sqlite"))
    passed = failed = 0
    for db in paths:
        rel = db.relative_to(root)
        if (db.is_symlink() or not db.resolve().is_relative_to(root)
                or db.resolve().is_relative_to(live)):
            print(f"SKIP (unsafe path): {rel}")
            failed += 1
            continue
        try:
            uri = db.resolve().as_uri() + "?mode=ro"
            with closing(sqlite3.connect(uri, uri=True)) as conn:
                conn.execute("PRAGMA query_only = ON")
                result = conn.execute("PRAGMA integrity_check").fetchall()
            if result == [("ok",)]:
                print(f"PASS: {rel}")
                passed += 1
            else:
                print(f"FAIL: {rel} ({len(result)} findings)")
                failed += 1
        except sqlite3.Error as exc:
            print(f"UNVERIFIED: {rel} ({exc.__class__.__name__})")
            failed += 1
    print(f"Databases tested: {len(paths)}")
    print(f"Passed: {passed}")
    print(f"Failed or unverified: {failed}")
    return 0 if paths and not failed else 1

if __name__ == "__main__":
    raise SystemExit(main())
