"""Read-only counter audit at the frozen Phase H commit. Run from the Git root."""
import csv
import io
import subprocess
from collections import Counter
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
REV = '2ef357d7ccf10591e08631fd739c96774bfddbe0'
V3 = 'baseline/runs/6c-v3/processed_mainonly.csv'
V3_HASH = 'bff138c2151c01499655ac2a8b7ee6f18945f079475298cf8994768e572a6967'
KEY = ('timestamp_us', 'branch_id', 'candidate_id')


def require(condition, msg):
    if not condition:
        raise SystemExit(msg)


def git(*args):
    p = subprocess.run(['git', '--no-pager', *args], stdout=subprocess.PIPE)
    require(p.returncode == 0, 'Cannot read Phase H Git history. Use the complete research checkout.')
    return p.stdout


def manifest(name):
    with (HERE/name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def blob(path, digest):
    data = git('cat-file', 'blob', REV + ':' + path)
    require(sha256(data).hexdigest() == digest, 'Digest differs for ' + path)
    return data


def scan(data):
    rows = csv.DictReader(io.StringIO(data.decode('utf-8-sig'), newline=''))
    names = set(rows.fieldnames or [])
    if 'path_length' not in names:
        return None
    require(set(KEY) <= names, 'Incomplete event key schema')
    n = equal = 0
    keys = set()
    for row in rows:
        n += 1
        equal += int(row['candidate_id']) == int(row['path_length'])
        keys.add(tuple((row[k] or '').strip() for k in KEY))
    return n, equal, keys


def sources():
    items = manifest('I_SOURCES.tsv')
    require(len({item['path'] for item in items}) == len(items) == 6, 'Source manifest')
    for item in items:
        path = item['path']
        lines = blob(path, item['sha256']).decode('utf-8', errors='replace').splitlines()
        if path.startswith('baseline/qsym/'):
            terms = ['g_candidate_id_counter = 0', 'g_branch_counter = 0', '++g_candidate_id_counter',
                     'g_branch_counter++', 'g_branch_counter, symbolized', '(unsigned long)path_length']
        elif path == 'scripts/extract_dataset.py':
            terms = ['"path_length"', '"candidate_id": c["candidate_id"]', 'row[col] = c.get(col, "")']
        else:
            terms = ["'structural': ['path_length']", "'baseline': ['path_length', 'branch_hit_count']"]
        for term in terms:
            require(any(term in line for line in lines), 'Missing source marker in '+path)
        change = git('log','-1','--format=%H %cs',REV,'--',path).decode().strip().split()
        require(len(change) == 2 and change[0].startswith(item['last_change'])
                and change[1] == item['date'], 'Last-change metadata differs for '+path)
    print('Six source hashes, history entries and text markers verified.')


def main():
    require(git('rev-parse','--is-shallow-repository').strip() == b'false', 'Use full Git history.')
    n, equal, target = scan(blob(V3, V3_HASH))
    require(n == equal == len(target) == 11625, 'v3 count or identity differs')
    print('11,625 unique v3 keys and equal counter pairs.')
    paths = git('ls-tree','-r','--name-only','-z',REV).decode(errors='replace').split(chr(0))
    files = [p for p in paths if p.startswith(('baseline/qsym/','baseline/runs/'))
             and p.endswith('/candidates.csv')]
    logs = manifest('I_LOGS.tsv')
    require(sorted(files) == sorted(r['path'] for r in logs), 'Log inventory differs')
    seen = set()
    statuses = Counter()
    total = 0
    for r in logs:
        name, digest, status = r['path'], r['sha256'], r['status']
        data = blob(name, digest)
        statuses[status] += 1
        if digest in seen:
            require(status == 'duplicate', name)
            continue
        seen.add(digest)
        observed = scan(data)
        if observed is None:
            require(status == 'no_path_length', name)
            continue
        n, equal, keys = observed
        hits = len(keys & target)
        require(status == 'counted' and (n, equal, hits) ==
                (int(r['rows']), int(r['equal']), int(r['v3_key_hits'])), name)
        require(n == equal and hits == 0, 'Counter mismatch or possible v3 link in '+name)
        total += n
        print(name, 'rows', n, 'equal', equal, 'v3 key hits', hits)
    require(total == 91780 and statuses == {'counted':5, 'duplicate':1, 'no_path_length':2},
            'Totals differ')
    sources()
    print('Phase I passed. Five distinct comparable files, 91,780 rows, zero exact v3 key matches.')
    print('The executed v3 build and raw event lineage remain unverified.')


if __name__ == '__main__':
    main()
