#!/usr/bin/env python3
"""Independent recomputation of the QAM hash chain, and release manifests.

  qamhash.py verify FILE.qam            recompute every claim hash and the record hash
  qamhash.py manifest FILE.qam OUT.json [FILES...] [--note TEXT]
                                        write SHA-256 sums of FILE.qam and FILES plus the record hash
  qamhash.py migrate FILE.qam [OUT.qam] re-hash a legacy MD5 record with SHA-512 (in place without OUT)
                                        and keep every old MD5 hash as a checked legacy line

Hash algorithm: the header line ``% hash sha512`` selects SHA-512; a record without that line is a legacy
MD5 record (all records before 24 Dec 2026) and stays valid.  New records are written with SHA-512.
``migrate`` adds ``% legacy md5 <key> <hash>`` for every claim and ``% legacy-record md5 <hash>``; ``verify``
recomputes the MD5 chain as well and checks every legacy line, so an old MD5 hash cited elsewhere still names
exactly this content.

Hash of a claim (same rule as qam.sty): the record's hash algorithm, upper-case hex, of the canonical line
    kind;key;frame;status;inputs;sources;statement
kind is input, claim, thesis, derive or convert(<map>); inputs are the listed inputs, sources the
hashes of the premises, both comma-separated; statement may carry a thesis or
an explicitly interpreted formula payload (qam-physics).
Record hash: the same algorithm over all claim hashes in declaration order, each followed by a comma.
Only the standard library is used.
"""
import hashlib, json, os, sys


ALGORITHMS = ("md5", "sha512")
DEFAULT = "sha512"   # for new records (decision of the author, 24 Dec 2026)
LEGACY = "md5"       # a record without a "% hash" line


def digest(s: str, algorithm: str = DEFAULT) -> str:
    if algorithm not in ALGORITHMS:
        raise ValueError(f"unknown hash algorithm {algorithm!r}, expected one of {ALGORITHMS}")
    return hashlib.new(algorithm, s.encode("utf-8")).hexdigest().upper()


def md5(s: str) -> str:
    return digest(s, "md5")


def sha512(s: str) -> str:
    return digest(s, "sha512")


def hash_header(algorithm: str) -> list:
    """Header lines naming the algorithm; empty for the legacy MD5 format, so old generators stay byte-identical."""
    return [] if algorithm == LEGACY else [f"% hash {algorithm}"]


def braces(field: str, name: str) -> list:
    assert field.startswith(name + " {") and field.endswith("}"), f"expected '{name} {{...}}', got '{field}'"
    inner = field[len(name) + 2:-1]
    return [x.strip() for x in inner.split(",") if x.strip()]


def parse(path):
    header, claims = {}, []
    with open(path, encoding="utf-8") as f:
        for n, raw in enumerate(f, 1):
            line = raw.rstrip("\n").strip()
            if not line:
                continue
            if line.startswith("%"):
                w = line[1:].split()
                if len(w) >= 4 and w[0] == "source" and w[2] in ALGORITHMS:
                    header["source"], header["source_alg"], header["source_hash"] = w[1], w[2], w[3]
                    if w[2] == "md5":
                        header["source_md5"] = w[3]
                elif len(w) == 2 and w[0] == "record":
                    header["record"] = w[1]
                elif len(w) == 2 and w[0] == "hash":
                    if "hash" in header:
                        raise ValueError(f"{path}:{n}: second '% hash' line")
                    header["hash"] = w[1]
                elif len(w) == 4 and w[0] == "legacy":
                    header.setdefault("legacy", []).append((n, w[1], w[2], w[3]))
                elif len(w) == 3 and w[0] == "legacy-record":
                    header.setdefault("legacy", []).append((n, w[1], None, w[2]))
                continue
            if " := " not in line or line.startswith("zf "):
                continue  # map, compare, independent and the ZF layer (zf, transport, ...): no hash
            key, rhs = line.split(" := ", 1)
            parts = rhs.split("; ")
            body, frame, status, inputs, hsh, sources = parts[:6]
            statement = "; ".join(parts[6:])
            if statement.startswith("statement "):
                statement = statement[len("statement "):]
            if body.startswith("<6,"):
                kind, prem = "input", []
            elif body in ("claim", "thesis"):
                kind, prem = body, []
            elif body.startswith("derive(") and body.endswith(")"):
                kind, prem = "derive", [x.strip() for x in body[7:-1].split(",") if x.strip()]
            elif body.startswith("convert(") and body.endswith(")"):
                g, p = [x.strip() for x in body[8:-1].split(",")]
                kind, prem = f"convert({g})", [p]
            else:
                raise ValueError(f"{path}:{n}: unknown declaration '{body}'")
            claims.append(dict(line=n, key=key, kind=kind, prem=prem,
                               frame=frame.removeprefix("frame "), status=status.removeprefix("status "),
                               inputs=braces(inputs, "inputs"), hash=hsh.removeprefix("hash "),
                               sources=braces(sources, "sources"), statement=statement))
    return header, claims


def md5_bytes_lf(raw):
    return bytes_hash_lf(raw, "md5")


def bytes_hash_lf(raw, algorithm):
    return hashlib.new(algorithm, raw.replace(b"\r\n", b"\n")).hexdigest().upper()


def canonical(c, sources):
    return ";".join([c["kind"], c["key"], c["frame"], c["status"], ",".join(c["inputs"]),
                     ",".join(sources), c["statement"]])


def chain(claims, algorithm):
    """{key: hash} and the record hash of the claims, recomputed from scratch with ``algorithm``."""
    known, order = {}, []
    for c in claims:
        h = digest(canonical(c, [known.get(p, "?") for p in c["prem"]]), algorithm)
        known[c["key"]] = h
        order.append(h)
    return known, digest("".join(h + "," for h in order), algorithm)


def verify(path, *, allow_crlf_source=False):
    header, claims = parse(path)
    algorithm = header.get("hash", LEGACY)
    errors, known = [], {}
    if algorithm not in ALGORITHMS:
        return header, claims, None, [f"unknown hash algorithm {algorithm!r} in '% hash' line"]
    for c in claims:
        expected_sources = [known.get(p, "?") for p in c["prem"]]
        if c["sources"] != expected_sources:
            errors.append(f"line {c['line']}: {c['key']}: sources {c['sources']} are not the hashes of its premises {c['prem']}")
        h = digest(canonical(c, c["sources"]), algorithm)
        if h != c["hash"]:
            errors.append(f"line {c['line']}: {c['key']}: hash {c['hash']} does not match its content (recomputed {h})")
        known[c["key"]] = c["hash"]
    record = digest("".join(c["hash"] + "," for c in claims), algorithm)
    if header.get("record") != record:
        errors.append(f"record hash {header.get('record')} does not match (recomputed {record})")
    legacy = header.get("legacy", [])
    if legacy:
        if algorithm == LEGACY:
            errors.append("legacy lines in a record that is itself in the legacy format")
        by_alg = {}
        for n, alg, key, old in legacy:
            if alg not in ALGORITHMS or alg == algorithm:
                errors.append(f"line {n}: legacy line with algorithm {alg!r}")
                continue
            if alg not in by_alg:
                by_alg[alg] = chain(claims, alg)
            hashes, old_record = by_alg[alg]
            want = old_record if key is None else hashes.get(key)
            what = "the record" if key is None else key
            if want is None:
                errors.append(f"line {n}: legacy {alg} hash for unknown claim {key}")
            elif want != old:
                errors.append(f"line {n}: legacy {alg} hash {old} of {what} does not match its content (recomputed {want})")
    src = header.get("source")
    if src:
        sp = os.path.join(os.path.dirname(path), src)
        if os.path.exists(sp):
            with open(sp, "rb") as f:
                raw = f.read()
            alg = header["source_alg"]
            m = hashlib.new(alg, raw).hexdigest().upper()
            lf_match = allow_crlf_source and bytes_hash_lf(raw, alg) == header["source_hash"].upper()
            if m != header["source_hash"].upper() and not lf_match:
                errors.append(f"source {src} has {alg} {m}, the record says {header['source_hash']}")
    return header, claims, record, errors


def migrate(path, out=None):
    """Re-hash a legacy MD5 record with SHA-512; the old hashes stay as checked legacy lines.

    Claim lines are rewritten with the new hashes and sources; comments and the ZF layer stay where they are.
    The old record must verify first, so no defect is carried over under a new hash."""
    header, claims, record, errors = verify(path)
    if errors:
        raise ValueError(f"{path}: the record does not verify, not migrated: " + "; ".join(errors))
    if header.get("hash", LEGACY) != LEGACY:
        raise ValueError(f"{path}: already uses {header['hash']}")
    new, new_record = chain(claims, DEFAULT)
    old = {c["key"]: c["hash"] for c in claims}
    by_line = {c["line"]: c for c in claims}
    with open(path, encoding="utf-8") as f:
        raw_lines = f.read().split("\n")
    body = []
    for n, raw in enumerate(raw_lines, 1):
        c = by_line.get(n)
        stripped = raw.strip()
        if c is not None:
            line = raw.replace(f"hash {c['hash']}", f"hash {new[c['key']]}", 1)
            srcs = ",".join(c["sources"])
            line = line.replace(f"sources {{{srcs}}}", "sources {" + ",".join(new[p] for p in c["prem"]) + "}", 1)
            body.append(line)
        elif stripped.startswith("%") and stripped[1:].split()[:1] == ["record"]:
            body.append(raw.replace(record, new_record, 1))
        else:
            body.append(raw)
    # header: after the leading comment lines
    k = 0
    while k < len(body) and body[k].strip().startswith("%"):
        k += 1
    legacy = [f"% legacy md5 {key} {h}" for key, h in old.items()] + [f"% legacy-record md5 {record}"]
    text = "\n".join(body[:k] + hash_header(DEFAULT) + legacy + body[k:])
    target = out or path
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    problems = verify(target)[3]
    if problems:
        raise ValueError(f"{target}: migrated record does not verify: " + "; ".join(problems))
    return new_record, record


def sha256(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main(argv):
    if len(argv) >= 2 and argv[0] == "verify":
        rc = 0
        for path in argv[1:]:
            _, claims, record, errors = verify(path)
            if errors:
                rc = 1
                print(f"{path}: {len(errors)} problem(s)")
                for e in errors:
                    print("  " + e)
            else:
                print(f"{path}: {len(claims)} claim hashes and the record hash {record[:8]} recomputed, all match")
        return rc
    if len(argv) >= 3 and argv[0] == "manifest":
        note = None
        if "--note" in argv:
            i = argv.index("--note"); note = argv[i + 1]; argv = argv[:i] + argv[i + 2:]
        qam, out, files = argv[1], argv[2], argv[3:]
        header, claims, record, errors = verify(qam)
        if errors:
            print("\n".join(errors)); return 1
        man = {"record_hash": record, "hash_algorithm": header.get("hash", LEGACY), "source": header.get("source"),
               "source_hash": header.get("source_hash"), "source_md5": header.get("source_md5"),
               "claims": {c["key"]: c["hash"] for c in claims},
               "files": {os.path.basename(p): sha256(p) for p in [qam] + files}}
        if note:
            man["checked"] = note
        with open(out, "w", encoding="utf-8") as f:
            json.dump(man, f, indent=1, ensure_ascii=False)
        print(f"{out}: manifest for {len(man['files'])} file(s), record {record[:8]}")
        return 0
    if len(argv) in (2, 3) and argv[0] == "migrate":
        try:
            new_record, old_record = migrate(argv[1], argv[2] if len(argv) == 3 else None)
        except ValueError as error:
            print(error); return 1
        print(f"{argv[-1]}: re-hashed with {DEFAULT}, record {new_record[:8]} (legacy md5 record {old_record[:8]} kept)")
        return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
