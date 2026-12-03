"""Index manuscript statements as unreviewed inventory, separate from QAM evidence."""

import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import re
import sqlite3


ENTRYPOINTS = {
    'full': 'sources/research/v480-companion.tex',
    'historical': 'sources/historical-witness.tex',
}


_ESCAPE_OR_COMMENT = re.compile(r'\\.|%[^\n]*', re.S)


def mask_comments(text):
    """Mask comments without changing offsets or line numbers.

    An escaped character (backslash plus the next character) is kept; a comment runs from % to the end of the line
    and becomes spaces of the same length. One regular-expression pass, same result as the former character loop.
    """
    return _ESCAPE_OR_COMMENT.sub(lambda m: m.group() if m.group().startswith('\\') else ' ' * len(m.group()), text)


# Round items: the research layers state results as \paragraph{Theoremlet v4.10.0-r21.12 (...)} and similar,
# not as theorem environments.  Only these headed kinds are registered; "Purpose.", "Proof sketch.", "Reading."
# and other prose paragraphs are not.
PARAGRAPH_KINDS = ('Theoremlet', 'Remark', 'Correction', 'Restatement', 'Definition', 'Lemma', 'Proposition', 'Corollary')
PARAGRAPH_END = re.compile(r'\\paragraph\{|\\(?:sub)*section\*?\{|\\clearpage\b|\\begin\{(?:theorem|lemma|proposition|corollary|'
                           r'definition|assumption|axiom|conjecture)\}')


def balanced(text, start):
    """Return the end offset of the brace group opening at text[start] == '{', or None."""
    depth = 0
    index = start
    while index < len(text):
        char = text[index]
        if char == '\\':
            index += 2
            continue
        if char == '{':
            depth += 1
        elif char == '}':
            depth -= 1
            if depth == 0:
                return index + 1
        index += 1
    return None


def paragraph_items(text, clean):
    """Yield (offset, end, kind, title) for headed round items; kind is e.g. 'paragraph-theoremlet'."""
    for match in re.finditer(r'\\paragraph\{', clean):
        close = balanced(clean, match.end() - 1)
        if close is None:
            continue
        title = clean[match.end():close - 1].strip()
        word = re.match(r'([A-Za-z]+)', title)
        if not word or word.group(1) not in PARAGRAPH_KINDS:
            continue
        following = PARAGRAPH_END.search(clean, close)
        end = following.start() if following else len(clean)
        while end > close and clean[end - 1].isspace():
            end -= 1
        yield match.start(), end, 'paragraph-' + word.group(1).lower(), text[match.end():close - 1].strip()


def collect(repo, entrypoint=ENTRYPOINTS['full']):
    repo = Path(repo).resolve()
    entry = repo / entrypoint
    root = entry.parent
    nodes = []
    seen = set()

    def add(key, parent, kind, source, line, text, digest):
        nodes.append((key, parent, kind, source, line, text, digest,
                      'imported-unreviewed', 'unspecified',
                      'Native interpretation and logical dependencies require review'))

    def visit(path, parent):
        path = path.resolve()
        if path in seen:
            return
        seen.add(path)
        relative = path.relative_to(repo).as_posix()
        raw = path.read_bytes()
        text = raw.decode('utf-8-sig')
        digest = hashlib.sha256(raw).hexdigest()
        key = 'file:' + relative
        add(key, parent, 'file', relative, 1, relative, digest)
        clean = mask_comments(text)
        events = re.compile(
            r'\\(?:input|include)\{([^}]+)\}|'
            r'\\begin\{(theorem|lemma|proposition|corollary|definition|assumption|axiom|conjecture)\}'
            r'(?:\[([^\]]*)\])?')
        for match in events.finditer(clean):
            line = clean.count('\n', 0, match.start()) + 1
            if match.group(1):
                name = match.group(1)
                candidates = [root / name, path.parent / name]
                candidates = [p if p.suffix else p.with_suffix('.tex') for p in candidates]
                target = next((p for p in candidates if p.is_file()), None)
                if target is None:
                    raise ValueError(f'Unresolved include {name} in {relative}:{line}')
                visit(target, key)
                continue
            kind = match.group(2)
            depth = 1
            end = None
            for closing in re.finditer(r'\\(begin|end)\{' + re.escape(kind) + r'\}', clean[match.end():]):
                depth += 1 if closing.group(1) == 'begin' else -1
                if depth == 0:
                    end = match.end() + closing.end()
                    break
            if end is None:
                raise ValueError(f'Unclosed {kind} at {relative}:{line}')
            statement = text[match.start():end]
            claim_key = f'{relative}:{line}:{kind}'
            add(claim_key, key, kind, relative, line, statement, digest)
        for start, end, kind, _ in paragraph_items(text, clean):
            line = clean.count('\n', 0, start) + 1
            add(f'{relative}:{line}:{kind}', key, kind, relative, line, text[start:end], digest)

    visit(entry, None)
    return nodes


def store_inventory(db, nodes):
    entries = {row[0]: row for row in nodes}
    db.execute('''CREATE TABLE IF NOT EXISTS manuscript_inventory (
            node_id TEXT PRIMARY KEY, parent_id TEXT, kind TEXT, source TEXT,
            line INTEGER, statement TEXT, source_sha256 TEXT, status TEXT,
            frame TEXT, missing_bridge TEXT)''')
    db.execute('DELETE FROM manuscript_inventory')
    db.executemany('INSERT INTO manuscript_inventory VALUES (?,?,?,?,?,?,?,?,?,?)', entries.values())
    return sum(row[2] == 'file' for row in entries.values()), len(entries)


def build(repo, database):
    nodes = [row for entry in ENTRYPOINTS.values() for row in collect(repo, entry)]
    database.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(database)) as db, db:
        files, count = store_inventory(db, nodes)
    print(json.dumps({'database': str(database), 'files': files,
                      'statements': count - files,
                      'status': 'imported-unreviewed', 'logical_edges': 0}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, default=Path('build/qam.sqlite3'))
    args = parser.parse_args()
    build(Path(__file__).resolve().parents[2], args.db)
