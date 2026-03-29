#!/usr/bin/env python3
"""file_hash2 - Multi-algorithm file hasher."""
import sys, argparse, json, hashlib, os

def hash_file(path, algos=None):
    if algos is None: algos = ["md5", "sha1", "sha256"]
    hashers = {a: hashlib.new(a) for a in algos}
    size = 0
    with open(path, "rb") as f:
        while True:
            chunk = f.read(8192)
            if not chunk: break
            size += len(chunk)
            for h in hashers.values(): h.update(chunk)
    return {"file": path, "size": size, "size_human": f"{size/1024:.1f}KB" if size < 1048576 else f"{size/1048576:.1f}MB", "hashes": {a: h.hexdigest() for a, h in hashers.items()}}

def main():
    p = argparse.ArgumentParser(description="File hasher")
    p.add_argument("files", nargs="+")
    p.add_argument("-a", "--algorithms", nargs="+", default=["md5","sha1","sha256"])
    p.add_argument("--verify", help="Expected hash to verify against")
    args = p.parse_args()
    results = [hash_file(f, args.algorithms) for f in args.files]
    if args.verify and len(results) == 1:
        match = any(h == args.verify.lower() for h in results[0]["hashes"].values())
        results[0]["verify"] = {"expected": args.verify, "match": match}
    print(json.dumps({"files": results}, indent=2))

if __name__ == "__main__": main()
