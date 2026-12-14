"""Move a training-only snapshot to a notebook and return results to the same repo."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import PackageNotFoundError, version
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import uuid
import zipfile

AREA = PurePosixPath('training/lunar-lander')
SOURCE_FILES = ('train.py', 'cloud_bridge.py', 'requirements-cloud.txt')
RESULT_FILES = ('model.zip', 'starting_model.zip', 'training.csv', 'receipt.json', 'train-source.py', 'random.gif', 'trained.gif', 'index.html')
MAX_BYTES = 64 * 1024 * 1024

def sha(data):
    return hashlib.sha256(data).hexdigest()

def snapshot_id(manifest):
    return sha(json.dumps({k:v for k,v in manifest.items()if k!='snapshot_id'},sort_keys=True,separators=(',',':')).encode())

def _read_archive(path, manifest_name):
    with zipfile.ZipFile(path) as z:
        names=z.namelist()
        if len(names)!=len(set(names)) or any(PurePosixPath(n).is_absolute() or '..' in PurePosixPath(n).parts or '\\' in n for n in names):
            raise ValueError('Unsafe or duplicate ZIP path')
        if sum(i.file_size for i in z.infolist())>MAX_BYTES:
            raise ValueError('Training ZIP exceeds the size limit')
        manifest=json.loads(z.read(manifest_name))
        files=manifest.get('files', {})
        if not files or set(names)!={manifest_name,*files}:
            raise ValueError('ZIP entries do not match the manifest')
        content={n:z.read(n) for n in files}
        if any(sha(data)!=files[n] for n,data in content.items()):
            raise ValueError('ZIP checksum mismatch')
        return manifest,content

def prepare(repo: Path, out: Path | None=None):
    repo=repo.resolve()
    if not ((repo/'AGENTS.md').is_file() or (repo/'.git').exists()):
        raise ValueError('Choose the existing student repo root with AGENTS.md or .git')
    area=repo/Path(AREA)
    if not area.resolve().is_relative_to(repo) or area.is_symlink() or any((area/name).is_symlink()for name in SOURCE_FILES):
        raise ValueError('Training source files must be local regular files, not symlinks')
    files={str(AREA/name):(area/name).read_bytes() for name in SOURCE_FILES}
    # No CV, application log, full AGENTS, .git, tokens or credentials are uploaded.
    try:
        head=subprocess.run(['git','-C',str(repo),'rev-parse','HEAD'],capture_output=True,text=True)
        commit=head.stdout.strip() if head.returncode==0 and re.fullmatch(r'[0-9a-f]{40,64}',head.stdout.strip()) else None
    except FileNotFoundError:commit=None
    manifest={'kind':'iist-training-snapshot-v2','repo_name':repo.name,'source_commit':commit,
              'created_at':datetime.now(timezone.utc).isoformat(),'files':{n:sha(b)for n,b in files.items()}}
    manifest['snapshot_id']=snapshot_id(manifest)
    out=out or repo/'build'/'training-uploads'/f'training-{uuid.uuid4().hex[:10]}.zip'
    out.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(out,'x',zipfile.ZIP_DEFLATED) as z:
        z.writestr('snapshot.json',json.dumps(manifest,indent=2))
        for n,b in files.items():z.writestr(n,b)
    registry=repo/'build'/'training-uploads'/f'{manifest["snapshot_id"]}.json'
    registry.parent.mkdir(parents=True,exist_ok=True);registry.write_text(json.dumps(manifest,indent=2))
    return out.resolve()

def read_snapshot(snapshot: Path):
    if snapshot.is_dir():
        manifest=json.loads((snapshot/'snapshot.json').read_text())
        names=set(manifest.get('files',{}))
        if names!={str(AREA/n)for n in SOURCE_FILES}:raise ValueError('Unexpected extracted training files')
        files={}
        for n in names:
            path=snapshot/n
            if not path.resolve().is_relative_to(snapshot.resolve()) or path.is_symlink():raise ValueError('Unsafe extracted input path')
            if path.stat().st_size>MAX_BYTES:raise ValueError('Input exceeds size limit')
            files[n]=path.read_bytes()
        if any(sha(b)!=manifest['files'][n]for n,b in files.items()):raise ValueError('Extracted input checksum mismatch')
    else:manifest,files=_read_archive(snapshot,'snapshot.json')
    if manifest.get('kind')!='iist-training-snapshot-v2' or set(files)!={str(AREA/n)for n in SOURCE_FILES}:
        raise ValueError('Not an IIST training-only snapshot')
    if manifest.get('snapshot_id')!=snapshot_id(manifest):raise ValueError('Snapshot identity mismatch')
    return manifest,files

def import_snapshot(snapshot: Path, workspace: Path):
    manifest,files=read_snapshot(snapshot)
    name=manifest.get('repo_name','')
    if not re.fullmatch(r'[A-Za-z0-9_. -]+',name) or name in ('.','..'):
        raise ValueError('Invalid repo name')
    repo=workspace/f'{name}-{manifest["snapshot_id"][:8]}'
    for n,b in files.items():
        target=repo/n
        if not target.resolve().is_relative_to(repo.resolve()):raise ValueError('Cloud path escapes this repo')
        if target.exists() and target.read_bytes()!=b:
            raise ValueError('Existing cloud training source differs; choose another workspace')
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(b)
    (repo/'snapshot.json').write_text(json.dumps(manifest,indent=2))
    return repo

def install_dependencies():
    if not (3,10)<=sys.version_info[:2]<(3,14):
        raise RuntimeError('Use a Python 3.10–3.13 runtime; classroom verification used Python 3.12')
    pip=[sys.executable,'-m','pip','install','--quiet','--disable-pip-version-check']
    subprocess.run([*pip,'swig==4.5.1'],check=True)
    try:
        from packaging.version import Version
        compatible=Version('2.8')<=Version(version('torch'))<Version('3.0')
    except (PackageNotFoundError,ValueError):compatible=False
    if not compatible:
        subprocess.run([*pip,'torch==2.15.0','--index-url','https://download.pytorch.org/whl/cpu'],check=True)
    subprocess.run([*pip,'gymnasium[box2d]==1.4.0','stable-baselines3==2.9.2','numpy>=1.26,<3','pillow>=10,<14'],check=True)
    return {n:version(n)for n in ['gymnasium','stable-baselines3','torch','numpy','pillow','swig']}

def run_training(repo: Path, steps=500_000, episodes=10):
    run_id='cloud-'+datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')+'-'+uuid.uuid4().hex[:6]
    out=repo/Path(AREA)/'runs'/run_id
    if not out.resolve().is_relative_to(repo.resolve()):raise ValueError('Run path escapes this repo')
    subprocess.run([sys.executable,str(repo/Path(AREA)/'train.py'),'--steps',str(steps),'--episodes',str(episodes),'--out',str(out)],check=True)
    receipt=json.loads((out/'receipt.json').read_text())
    if receipt['status']!='completed' or receipt['script_sha256']!=sha((out/'train-source.py').read_bytes()):
        raise ValueError('Training receipt/source mismatch')
    if receipt['evaluation_seeds']!=[x['seed']for x in receipt['random']] or receipt['evaluation_seeds']!=[x['seed']for x in receipt['trained']]:
        raise ValueError('Evaluation seeds do not match')
    return out

def export_results(repo: Path, out: Path, snapshot: Path):
    original=json.loads((repo/'snapshot.json').read_text())
    if out.parent.resolve()!=(repo/Path(AREA)/'runs').resolve():
        raise ValueError('Output must be inside this repo training runs')
    files={str(AREA/'runs'/out.name/n):(out/n).read_bytes()for n in RESULT_FILES}
    supplied,_=read_snapshot(snapshot)
    if supplied['snapshot_id']!=original['snapshot_id']:raise ValueError('Input snapshot changed')
    manifest={'kind':'iist-training-results-v2','repo_name':original['repo_name'],
              'snapshot_id':original['snapshot_id'],'source_commit':original['source_commit'],
              'run_id':out.name,'files':{n:sha(b)for n,b in files.items()}}
    target=repo.parent/f'{out.name}-results.zip'
    with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED)as z:
        z.writestr('results.json',json.dumps(manifest,indent=2))
        for n,b in files.items():z.writestr(n,b)
    return target

def restore(repo: Path, bundle: Path):
    repo=repo.resolve();manifest,files=_read_archive(bundle,'results.json')
    run_id=manifest.get('run_id','')
    if manifest.get('kind')!='iist-training-results-v2' or manifest.get('repo_name')!=repo.name or not re.fullmatch(r'cloud-[A-Za-z0-9-]+',run_id):
        raise ValueError('These results belong to a different repo or run')
    if set(files)!={str(AREA/'runs'/run_id/n)for n in RESULT_FILES}:
        raise ValueError('Unexpected training result files')
    identity=manifest.get('snapshot_id','')
    if not re.fullmatch(r'[0-9a-f]{64}',identity):raise ValueError('Invalid snapshot identity')
    registry=repo/'build'/'training-uploads'/f'{identity}.json'
    if not registry.is_file():raise ValueError('Original snapshot receipt is missing from this repo')
    original=json.loads(registry.read_text())
    receipt=json.loads(files[str(AREA/'runs'/run_id/'receipt.json')])
    expected=original['files'][str(AREA/'train.py')]
    if receipt.get('status')!='completed' or receipt.get('script_sha256')!=expected or sha(files[str(AREA/'runs'/run_id/'train-source.py')])!=expected:
        raise ValueError('Result does not match this repo training source')
    out=repo/Path(AREA)/'runs'/run_id
    if not out.resolve().is_relative_to(repo):raise ValueError('Restored run path escapes this repo')
    if out.exists():raise ValueError('Run already exists; nothing overwritten')
    for n,b in files.items():
        target=repo/n;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
    (out/'cloud-lineage.json').write_text(json.dumps(manifest,indent=2))
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['prepare','restore']);p.add_argument('--repo',type=Path,required=True);p.add_argument('--out',type=Path);p.add_argument('--results',type=Path);a=p.parse_args()
    if a.action=='restore' and a.results is None:p.error('restore requires --results')
    print(prepare(a.repo,a.out)if a.action=='prepare'else restore(a.repo,a.results))
