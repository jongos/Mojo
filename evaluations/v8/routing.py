from pathlib import Path
import argparse,json,os,platform,shutil,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[2]
PROMPTS = {
    'explicit': 'Use $mojo-language. Read .agents/skills/mojo-language/SKILL.md before tightening "The office is currently open now."',
    'edit': 'Tighten this repetitive AI answer and remove extra caveats. "It should be noted that the gallery may reopen Friday if the permit arrives. Please note that this depends on the permit."',
    'handoff': 'Write a concise agent handoff. Lou approved the proof. A print request timed out. Kim must check the queue before retrying.',
    'math': 'Compute 19 times 23.',
    'sort': 'Sort 41, 8, 29 in ascending order.',
    'code': 'Return only a Python expression to reverse a list named items.',
    'unit': 'Convert 2.5 kilometers to meters.',
}


def probe(pair):
    mode, key = pair
    with tempfile.TemporaryDirectory(dir=os.environ.get("MOJO_TRIAL_ROOT")) as folder:
        project = Path(folder)
        if os.name == "nt":
            subprocess.run(["icacls", str(project), "/inheritance:e"], check=True, stdout=subprocess.DEVNULL)
        skill = project / '.agents/skills/mojo-language'
        shutil.copytree(ROOT / 'skills/mojo-language', skill)
        if mode == 'rule':
            rule = next(line[2:] for line in (ROOT / 'evaluations/v7/README.md').read_text(encoding='utf8').splitlines() if line.startswith('> For requests'))
            (project / 'AGENTS.md').write_text(rule, encoding='utf8')
        env = os.environ.copy()
        if os.name == 'nt':
            env.pop('CODEX_WINDOWS_REGISTERED_CORE', None)
        result = subprocess.run([cli, 'exec', '--ephemeral', '--skip-git-repo-check', '-s', 'read-only', '--json', '--', PROMPTS[key]], cwd=project, env=env, capture_output=True, encoding='utf8', errors='replace', timeout=150)
        reads = attempts = 0
        answer = ''
        for line in result.stdout.splitlines():
            event = json.loads(line)
            if event.get('type') != 'item.completed':
                continue
            item = event['item']
            cmd = item.get('command','').replace(chr(92),'/').lower()
            if '.agents/skills/mojo-language/skill.md' in cmd:
                attempts += 1
                if item.get("exit_code") != 0:
                    print("Read failure", item.get("exit_code"), item.get("aggregated_output", "")[-230:], flush=True)
                if item.get('exit_code') == 0 and 'name: mojo-language' in item.get('aggregated_output',''):
                    reads += 1
            if item['type'] == 'agent_message':
                answer = item['text']
        row = dict(mode=mode, task=key, attempts=attempts, reads=reads, answer=answer, exit=result.returncode)
        print(mode, key, attempts, reads, result.returncode, flush=True)
        if result.returncode or not answer:
            raise RuntimeError('Incomplete CLI session for '+key)
        return row


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('cli')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a new output path to preserve earlier evidence.")
    cli = str(Path(args.cli).resolve(strict=True))
    version = subprocess.check_output([cli,'--version'],text=True).strip()
    rows = [probe(('plain','explicit'))]
    if not rows[0]['reads']:
        raise SystemExit('Project entrypoint read failed. Stop before implicit trials.')
    with ThreadPoolExecutor(max_workers=2) as pool:
        rows.extend(pool.map(probe, [(m,k) for m in ('plain','rule') for k in PROMPTS if k != 'explicit']))
    args.output.write_text(json.dumps(dict(system=platform.system(),version=version,results=rows),indent=2,ensure_ascii=False)+'\n',encoding='utf8')
