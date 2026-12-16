"""Build the static site and deterministic downloads from tracked files only."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
tracked = [Path(p) for p in subprocess.check_output(
    ['git','ls-files','-z'], cwd=ROOT, text=True).split('\0') if p]
for path in tracked:
    if (ROOT/path).is_symlink() or any(
        p.startswith('.env') or p in {'.git','.dev.vars','.DS_Store','__pycache__'}
        or p.endswith(('.pem','.key','.sqlite','.log','.p12')) for p in path.parts
    ):
        raise ValueError(f'Unexpected file {path}')

core = Path('plugins/academic-research-toolkit')
skills_root = core / 'skills'
skill_dirs = {skills_root / path.parts[len(skills_root.parts)]
              for path in tracked if path.is_relative_to(skills_root)
              and len(path.parts) >= len(skills_root.parts) + 2}
if not skill_dirs:
    raise ValueError('No tracked skills found')
skill_files = {folder / 'SKILL.md' for folder in skill_dirs}
missing = skill_files.difference(tracked)
if missing:
    raise ValueError(f'Missing tracked skill instructions: {sorted(map(str, missing))}')

if OUT.is_symlink():
    raise ValueError('Refusing to overwrite a symlink')
if OUT.exists():
    shutil.rmtree(OUT)
downloads = OUT/'research'
downloads.mkdir(parents=True)
for path in tracked:
    if path.parts[0]=='website':
        dst=OUT/path.relative_to('website')
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ROOT/path,dst)

def package(name, directory, include):
    with zipfile.ZipFile(downloads/name,'w',compression=zipfile.ZIP_DEFLATED) as archive:
        for path in tracked:
            if path in (Path('LICENSE'), Path('NOTICE'), Path('CITATION.cff')):
                rel=path
            elif path.is_relative_to(directory):
                rel=path.relative_to(directory)
                if not include(rel):
                    continue
            else:
                continue
            data=(ROOT/path).read_bytes()
            if path.suffix=='.json':
                json.loads(data)
            # The public OpenAI upload requires per-server OAuth metadata.
            # Keep the portable desktop manifest compliant with Agent Plugins 1.0.
            if name=='academic-research-toolkit.zip' and rel.as_posix()=='mcp.json':
                config=json.loads(data)
                config['mcpServers']['openalex']['extensions']=json.loads(
                    (ROOT/'scripts/openalex-auth.json').read_text())
                data=(json.dumps(config,indent=2)+'\n').encode()
            info=zipfile.ZipInfo(rel.as_posix())
            info.create_system=3
            info.external_attr=(0o100755 if (ROOT/path).stat().st_mode & 0o111 else 0o100644)<<16
            archive.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED)

shutil.copyfile(ROOT/'CITATION.cff', downloads/'CITATION.cff')
shutil.copyfile(ROOT/core/'assets/logo.svg',downloads/'logo.svg')
package('academic-research-toolkit.zip',core,lambda p:p.parts[0] in {
    'plugin.json','mcp.json','skills','assets','upstream','README.md','CONNECTORS.md'})
package('desktop.zip',Path('.'),lambda p:p.parts[0] in {
    '.agents','.claude-plugin','plugins','README.md'})
with (downloads/'SHA256SUMS').open('w') as f:
    for file in sorted(downloads.glob('*.zip')):
        with zipfile.ZipFile(file) as z:
            invalid = z.testzip()
            if invalid:
                raise ValueError(f'Corrupt archive member: {invalid}')
            prefix = Path('.') if file.name == 'desktop.zip' else core
            packaged = {prefix / entry for entry in z.namelist()
                        if entry.endswith('/SKILL.md') and (prefix / entry).parent.parent == skills_root}
            if packaged != skill_files:
                raise ValueError(f'Unexpected skill set in {file.name}: {packaged ^ skill_files}')
            print(file.name, len(z.namelist()),'files,',len(packaged),'skills')
        print(hashlib.sha256(file.read_bytes()).hexdigest(),file.name,sep='  ',file=f)
