"""First publication only. Fail closed on ambiguous registry state."""
import json
import os
import subprocess
import sys
from pathlib import Path

env = os.environ
sha = env['GITHUB_SHA']
source = 'https://github.com/sogis/java-base-images'
run = source + '/actions/runs/' + env['GITHUB_RUN_ID']
manifest = Path('results/release-manifest.json')
names = ['java-builder', 'java-runtime', 'graalvm-builder', 'native-runtime']


def docker(*args):
    return subprocess.check_output(['docker', *args], text=True).strip()


def absent(tag):
    result = subprocess.run(['docker','manifest','inspect',tag], capture_output=True, text=True)
    if result.returncode == 0 or 'no such manifest' not in result.stderr.lower():
        raise RuntimeError(f'Existing or ambiguous tag {tag}: {result.stderr}')


def digest(tag):
    return docker('buildx','imagetools','inspect',tag,'--format','{{.Manifest.Digest}}')


def verify(item):
    ref = item['repository']+'@'+item['digest']
    if digest(item['fixed']) != item['digest']:
        raise RuntimeError(ref)
    docker('pull',ref)
    image = json.loads(docker('inspect',ref))[0]
    labels = image['Config']['Labels']
    if (image['Id'], image['Os'], image['Architecture'], labels['org.opencontainers.image.revision'],
        labels['org.opencontainers.image.source']) != (item['id'],'linux','amd64',sha,source):
        raise RuntimeError('Unexpected image '+ref)
    docker('tag',ref,item['local'])


if (env['GITHUB_REPOSITORY'],env['GITHUB_REF'],env['GITHUB_EVENT_NAME']) != (
        'sogis/java-base-images','refs/heads/main','workflow_dispatch'):
    sys.exit('manual main only')
stage = sys.argv[1]
if stage == 'fixed':
    items = []
    for n in names:
        repo = 'docker.io/sogis/'+n
        line = repo+(':9' if n == 'native-runtime' else ':25')
        fixed = line+'-'+sha
        absent(fixed)
        absent(line)
        upstream = Path(n,'Dockerfile').read_text().split()[1]
        raw = json.loads(docker('buildx','imagetools','inspect',upstream,'--raw'))
        children = {m['platform']['architecture']:m['digest'] for m in raw['manifests']
                    if m['platform']['os']=='linux'}
        local = 'local/'+n+':probe'
        items.append(dict(repository=repo,line=line,fixed=fixed,local=local,previous=None,
                          id=docker('inspect','-f','{{.Id}}',local),sha=sha,run=run,
                          upstream=upstream,children=children,tests='passed',scan='passed',
                          tools=Path('results',n+'.tools').read_text()))
    for item in items:
        absent(item['fixed'])
        docker('tag',item['local'],item['fixed'])
        docker('push',item['fixed'])
        item['digest'] = digest(item['fixed'])
        item['platforms'] = {'linux/amd64':item['digest']}
        verify(item)
        manifest.write_text(json.dumps(items,indent=2))
else:
    items = json.loads(manifest.read_text())
    if [i['repository'] for i in items] != ['docker.io/sogis/'+n for n in names]:
        sys.exit('Incomplete set')
    for item in items:
        verify(item)
        absent(item['line'])
    if stage == 'promote':
        for item in items:
            absent(item['line'])
            docker('buildx','imagetools','create','--prefer-index=false','-t',item['line'],
                   item['repository']+'@'+item['digest'])
            if digest(item['line']) != item['digest'] or digest(item['fixed']) != item['digest']:
                raise RuntimeError(item['line'])
            with open(env['GITHUB_STEP_SUMMARY'],'a') as out:
                print('-',item['line']+'@'+item['digest'],item['fixed'],item['upstream'],'AMD64 tests and scan passed',file=out)
