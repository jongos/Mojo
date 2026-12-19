"""Prepare anonymous answers or tally a completed review."""
import argparse
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / (name + '.json')).read_text(encoding='utf-8'))


def write(name, data):
    (ROOT / (name + '.json')).write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def check(ok, message):
    if not ok:
        raise ValueError(message)


def indexed(name, ids):
    rows = read(name)
    keyed = {row['id']: row for row in rows}
    check(len(rows) == len(keyed) and set(keyed) == ids, name)
    return keyed


def run(command):
    fresh, old = read('cases'), read('regressions')
    tasks = fresh + old
    ids = {x['id'] for x in tasks}
    check(len(fresh) == 16 and len(old) == 2 and len(ids) == 18, 'case coverage')
    rubric = read('rubric') | read('regression-rubric')
    check(set(rubric) == ids, 'rubric coverage')
    names = ['previous', 'short', 'revised']
    outputs = {name: indexed(name, ids) for name in names}
    rng = random.Random(74129)
    mapping, packet = {}, []
    for task in tasks:
        key = task['id']
        mapping[key] = dict(zip('ABC', rng.sample(names, 3)))
        answers = {label: outputs[name][key]['output'] for label, name in mapping[key].items()}
        check(all(isinstance(x, str) and x.strip() for x in answers.values()), key)
        packet.append(dict(task, rubric=rubric[key], answers=answers))
    if command == 'prepare':
        write('review', packet)
        write('mapping', mapping)
        return
    check(read('review') == packet and read('mapping') == mapping, 'review inputs changed')
    judgments = indexed('judgments', ids)
    metrics = ['critical', 'comprehension', 'unnecessary']
    results = {}
    for group, rows in [('fresh', fresh), ('regressions', old)]:
        totals = {name: {metric: [] for metric in metrics} for name in names}
        for row in rows:
            key = row['id']
            assessments = judgments[key]['assessments']
            check(set(assessments) == set('ABC'), key)
            for label, assessment in assessments.items():
                for metric in metrics:
                    check(type(assessment[metric]) is bool, key)
                    if assessment[metric]:
                        totals[mapping[key][label]][metric].append(key)
        results[group] = totals
    write('summary', results)
    for group, totals in results.items():
        for name, values in totals.items():
            print(group, name, {key: len(ids) for key, ids in values.items()})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['prepare', 'score'])
    run(parser.parse_args().command)
