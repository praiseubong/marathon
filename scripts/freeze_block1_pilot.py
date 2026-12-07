"""Fingerprint a supplied offline course pack and prepare an empty pilot cohort."""
from hashlib import sha256
from pathlib import Path, PurePosixPath
import argparse
import json
import stat
import sys
import zipfile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fingerprint(pack):
    files=[]
    seen=set()
    with zipfile.ZipFile(pack) as archive:
        for entry in archive.infolist():
            # Windows ZipInfo normalizes backslashes; inspect the original name.
            name=entry.orig_filename
            path=PurePosixPath(name)
            require(name and '\x00' not in name and '\\' not in name and ':' not in name and not path.is_absolute()
                    and '..' not in path.parts and name==path.as_posix()+('/' if entry.is_dir() else ''),
                    'Unsafe or noncanonical archive path: '+name)
            require(name not in seen, 'Duplicate archive path: '+name)
            seen.add(name)
            require(not stat.S_ISLNK(entry.external_attr >> 16), 'Archive symlinks are unsupported.')
            if entry.is_dir():
                continue
            digest=sha256()
            with archive.open(entry) as stream:
                for chunk in iter(lambda: stream.read(1024*1024), b''):
                    digest.update(chunk)
            files.append({'path':name,'bytes':entry.file_size,'sha256':digest.hexdigest()})
    require('index.html' in seen and any(f['path'].startswith('assets/') for f in files)
            and any(f['path'].startswith('downloads/') for f in files), 'Expected an entire offline course pack.')
    files.sort(key=lambda f:f['path'])
    encoded=json.dumps(files,sort_keys=True,separators=(',',':')).encode('utf-8')
    return {'version':1,'courseRevision':'block1-sha256:'+sha256(encoded).hexdigest(),
            'files':files,'status':'Course fingerprint only; no learner observations or mastery decision.'}


def check_manifest(pack, manifest):
    actual=fingerprint(pack)
    require(manifest==actual, 'Course pack differs from the frozen manifest; preserve both revisions and start a new round after reviewing changes.')
    return actual


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pack',required=True,type=Path)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--manifest-out',type=Path)
    mode.add_argument('--check',type=Path,help='Verify a previously frozen manifest against this pack.')
    parser.add_argument('--cohort-out',type=Path)
    parser.add_argument('--pilot-id')
    parser.add_argument('--template',type=Path,default=Path(__file__).resolve().parents[1]/'pilot/block1-pilot-template.json')
    args=parser.parse_args()
    if args.check:
        require(args.cohort_out is None and args.pilot_id is None, 'Check mode does not create cohort records.')
        result=check_manifest(args.pack,json.loads(args.check.read_text(encoding='utf-8-sig')))
        print('Verified frozen course: '+result['courseRevision'])
        return
    require(bool(args.cohort_out)==bool(args.pilot_id), 'Provide both --cohort-out and --pilot-id to prepare an empty cohort.')
    outputs=[p.resolve() for p in (args.manifest_out,args.cohort_out) if p]
    inputs={args.pack.resolve(),args.template.resolve()}
    require(len(set(outputs))==len(outputs) and not inputs.intersection(outputs), 'Input and output paths must be distinct.')
    require(all(p.parent.is_dir() and not p.exists() for p in outputs), 'Use new output paths in existing folders; existing files will not be overwritten.')
    manifest=fingerprint(args.pack)
    cohort=None
    if args.cohort_out:
        require(args.pilot_id.strip(), 'Pilot ID must be nonempty.')
        cohort=json.loads(args.template.read_text(encoding='utf-8-sig'))
        require(cohort.get('version')==1 and cohort.get('learners')==[], 'Use the supplied empty template, never an existing learner cohort.')
        cohort.update(pilotId=args.pilot_id,courseRevision=manifest['courseRevision'])
    # Exclusive creation also protects against a file appearing after validation.
    with args.manifest_out.open('x',encoding='utf-8') as stream:
        stream.write(json.dumps(manifest,indent=2)+'\n')
    if cohort is not None:
        with args.cohort_out.open('x',encoding='utf-8') as stream:
            stream.write(json.dumps(cohort,indent=2)+'\n')
    print('Frozen course: '+manifest['courseRevision'])
    print('No learner observations collected.')


if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError,TypeError,zipfile.BadZipFile) as error:
        print('Cannot freeze/check pilot course: '+str(error),file=sys.stderr)
        sys.exit(2)
