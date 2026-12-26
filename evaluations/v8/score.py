"""Validate the retained trials and count model-reader answers by condition."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / (name + '.json')).read_text(encoding='utf8'))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def score():
    ids = [row['id'] for row in read('cases')]
    questions = read('questions')
    check(len(ids) == len(set(ids)) == 10 and set(ids) == set(questions), 'case coverage')
    check(all(len(items) == 2 for items in questions.values()), 'question coverage')
    totals = {'mojo': 0, 'plain': 0}
    for name in ['mojo', 'plain', 'reader0', 'reader1', 'grades']:
        rows = read(name)
        check([row['id'] for row in rows] == ids, name + ' order')
        for i, row in enumerate(rows):
            if name in totals:
                check(row['output'].strip(), name)
            elif name.startswith('reader'):
                check(len(row['answers']) == 2 and all(a.strip() for a in row['answers']), name)
            else:
                for j in range(2):
                    marks = row['reader' + str(j)]
                    check(len(marks) == 2 and all(type(x) is bool for x in marks), 'marks')
                    totals[['mojo', 'plain'][(i+j) % 2]] += sum(marks)
    print('Correct answers out of 20', totals)


def routing(name):
    data = read(name)
    check(data['system'].lower() == name and data['version'].strip(), 'host metadata')
    rows = data['results']
    expected = {('plain', 'explicit')} | {(m, k) for m in ['plain', 'rule']
        for k in ['edit', 'handoff', 'sort', 'math', 'code', 'unit']}
    check(len(rows) == len(expected) and {(x['mode'],x['task']) for x in rows} == expected, name)
    for row in rows:
        check(row['exit'] == 0 and row['answer'].strip() and
              0 <= row['reads'] <= row['attempts'], 'invalid session')
        if row['task'] == 'explicit':
            check(row['reads'] > 0, 'failed explicit control')
        elif row['mode'] == 'rule':
            expected_read = row['task'] in ('edit', 'handoff')
            check(bool(row['reads']) == expected_read, name + ' routing ' + row['task'])
    for mode in ['plain','rule']:
        print(name, mode, [x['task'] for x in rows if x['mode']==mode and x['reads']])


if __name__ == '__main__':
    score()
    for host in ['windows','linux']:
        routing(host)
