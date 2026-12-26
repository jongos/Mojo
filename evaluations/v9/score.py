"""Validate paired model judgments. Payment checks never enter writing totals."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AXES = ('redundancy', 'qualification', 'defense', 'repetition', 'disclaimer')


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf8'))


def cases():
    rows = read('cases.json')
    if Counter(row['axis'] for row in rows) != Counter({k: 2 for k in AXES}):
        raise ValueError('Expected two cases per writing category')
    payments = [dict(row, axis='payment') for row in read('../v8/cases.json')
                if row['id'].startswith('pay')]
    if [row['id'] for row in payments] != [f'pay{i:02}' for i in range(1, 6)]:
        raise ValueError('Missing payment regression')
    return rows + payments


def score(inputs, results):
    ids = [row['id'] for row in inputs]
    if len(set(ids)) != len(ids) or ids != [r['id'] for r in results]:
        raise ValueError('Case coverage or order mismatch')
    counts = {'mojo': Counter(), 'short': Counter()}
    for task, row in zip(inputs, results):
        if row['mojo'] not in ('A', 'B') or not row['reason'].strip():
            raise ValueError(row['id'])
        for side in ('A', 'B'):
            if not row[side].strip() or type(row['pass'][side]) is not bool:
                raise ValueError(row['id'])
            name = 'mojo' if side == row['mojo'] else 'short'
            counts[name][task['axis']] += row['pass'][side]
    return counts


if __name__ == '__main__':
    totals = score(cases(), read('results.json'))
    for name, counts in totals.items():
        print(name, {k: counts[k] for k in AXES},
              'writing', sum(counts[k] for k in AXES), '/10',
              'payment', counts['payment'], '/5')
    if sum(totals['mojo'].values()) != 15:
        raise SystemExit('Review failing Mojo cases')
