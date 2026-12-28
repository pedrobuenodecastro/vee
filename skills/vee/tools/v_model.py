"""Build the V-model page from a Vee project's files.

    python3 v_model.py <project folder> <page to write>

Tests come from requirements.md and results.md, their level from architecture.md, and everything else from status.md
(its layout is in guides/v-model.md). Files that don't exist yet leave their part of the V empty.
"""
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

STATUSES = {'proven', 'estimated pass', 'failed', 'out of date', 'not tested', 'needs a physical test'}
STEPS = ['Requirements', 'Architecture', 'Parts', 'Design', 'Build']
MARKS = {'x': 'done', '~': 'part', ' ': 'none', '?': 'ask'}


def read(folder, name):
    p = folder / name
    return p.read_text(encoding='utf-8') if p.exists() else ''


def sections(text):
    """Heading -> body, for every '## ' heading."""
    out = {}
    for s in re.split(r'^## ', text, flags=re.M)[1:]:
        head, _, body = s.partition('\n')
        out[head.strip()] = re.split(r'^# ', body, flags=re.M)[0]
    return out


def levels(arch):
    """Block -> how deep it is: 0 the product, 1 its subsystems, 2 and more the parts."""
    parent = {}
    for name, body in sections(arch).items():
        kind = body.split('\n')[0]
        if '·' in kind:
            m = re.search(r'part of: ([^·\n]+)', kind)
            parent[name] = m[1].strip() if m else None

    def depth(b, seen=()):
        return 0 if not parent.get(b) or b in seen else 1 + depth(parent[b], (*seen, b))
    return {b: depth(b) for b in parent}


def results(text):
    rows = {}
    for line in text.splitlines():
        if re.match(r'\| T-\d+[a-z]? \|', line):
            c = [x.strip().replace('\\|', '|') for x in re.split(r'(?<!\\)\|', line)[1:-1]]
            if len(c) != 7:
                sys.exit(f'results.md: {c[0]} has {len(c)} columns instead of 7')
            if c[4] not in STATUSES:
                sys.exit(f'results.md: {c[0]} has the unknown status "{c[4]}"')
            rows[c[0]] = c
    return rows


def tests(req, arch, res, warn):
    depth, out = levels(arch), []
    for head, body in sections(req.split('\n## Removed')[0]).items():
        m = re.match(r'(R-\d+) (.+)', head)
        if not m:
            continue
        field = {k: v.strip() for k, v in re.findall(r'(block|limit|from): ([^·\n]+)', body)}
        block, source = field.get('block', ''), field.get('from', '')
        level = min(depth[block], 2) if block in depth else 0 if source == 'user' else 1
        for t, method in re.findall(r'^- test (T-\d+[a-z]?) \(([^)]+)\)', body, re.M):
            r = res.pop(t, None)
            if res and not r:
                warn.append(f'{t} has no row in results.md')
            out.append(dict(id=t, req=m[1], name=m[2], text=body.strip().split('\n')[0], method=method, level=level,
                            parents=re.findall(r'R-\d+', source), limit=r[3] if r else field.get('limit', ''),
                            got='' if not r or r[2] == '-' else r[2], status=r[4] if r else 'not tested',
                            note='' if not r or r[6] == 'nothing run yet' else r[6]))
    warn += [f'{t} is in results.md but not in requirements.md' for t in res]
    return out


def main():
    folder, page = Path(sys.argv[1]), Path(sys.argv[2])
    warn, status = [], sections(read(folder, 'status.md'))
    if not status:
        warn.append('there is no status.md, so the left side of the V is empty')
    req = read(folder, 'requirements.md')
    steps = {}
    for s in STEPS:
        steps[s] = [[MARKS[m], *t.split(' · ', 1)] for m, t in re.findall(r'^- \[([x~ ?])\] (.+)$', status.get(s, ''), re.M)]
        lines = len(re.findall(r'^- ', status.get(s, ''), re.M))
        if lines != len(steps[s]):
            warn.append(f'status.md, {s}: {lines - len(steps[s])} line(s) without a [x], [~], [ ] or [?] mark')
    hazards = [h.split(' · ') for h in re.findall(r'^- (.+)$', status.get('Hazards', ''), re.M)]
    title = re.match(r'# ([^:\n]+)', req)
    git = subprocess.run(['git', '-C', str(folder), 'log', '-1', '--format=%h'], capture_output=True, text=True)
    now = datetime.now()
    data = dict(name=title[1].strip() if title else 'Project', steps=steps, hazards=hazards,
                tests=tests(req, read(folder, 'architecture.md'), results(read(folder, 'results.md')), warn),
                date=f'{now.day} {now:%B %Y, %H:%M}', version=git.stdout.strip())
    html = (Path(__file__).parent / 'v-model.html').read_text(encoding='utf-8')
    name = data['name'].replace('&', '&amp;').replace('<', '&lt;')
    page.write_text(html.replace('__NAME__', name).replace('/*DATA*/', json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')),
                    encoding='utf-8')
    count = {s: sum(t['status'] == s for t in data['tests']) for s in sorted(STATUSES)}
    print(f'{len(data["tests"])} tests:', ', '.join(f'{n} {s}' for s, n in count.items() if n) or 'none', f'· {len(hazards)} hazards')
    for w in warn:
        print('CHECK:', w)


main()
