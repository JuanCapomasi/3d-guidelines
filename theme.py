"""Offline authoring and Hex reproduction. No imports from the target project."""
import argparse
import json
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'duplicate field ' + key)
        result[key] = value
    return result


def read(path):
    return json.loads((ROOT/path).read_text(encoding='utf-8'), object_pairs_hook=unique)


def dump(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + '\n').encode()


def validate(x, schema, path):
    if 'const' in schema:
        require(type(x) is type(schema['const']) and x == schema['const'], path+' has wrong constant')
    t = schema.get('type')
    if t:
        require(type(x) in {'array': (list,), 'object': (dict,), 'string': (str,),
                            'number': (int,float), 'boolean': (bool,)}[t], path+' must be '+t)
    if isinstance(x, dict):
        for key in schema.get('required', []):
            require(key in x, path+' missing '+key)
        for key, value in x.items():
            field = schema.get('properties', {}).get(key, schema.get('additionalProperties'))
            require(isinstance(field, dict), path+' unknown key '+key)
            validate(value, field, path+'/'+key)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            validate(v, schema['items'], path+'/'+str(i))
    elif isinstance(x, str) and 'pattern' in schema:
        require(re.fullmatch(schema['pattern'], x), path+' invalid format')
    elif type(x) in (float, int):
        require(math.isfinite(x), path+' must be finite')


def distinct(rows, name):
    require(all(x.strip() for x in rows) and len(set(rows)) == len(rows), 'empty or duplicate '+name)
    return set(rows)


def file_path(path):
    require(all(p not in ('', '.', '..') and re.fullmatch(r'[A-Za-z0-9_.-]+', p)
                for p in path.split('/')), 'invalid relative path '+path)
    return ROOT/'theme'/path


def definition(final):
    d = read('theme/definition.json')
    require(d['status'] == 'draft', 'keep the source in draft status')
    d['status'] = 'built'
    validate(d, read('schemas/theme-definition.schema.json'), 'theme')
    refs = d['references']
    for k, n in [('texture',24), ('glyph',10), ('emoji',6)]:
        require(sum(v['category']==k for v in refs)==n, 'need '+str(n)+' '+k+' slots')
    require(len(refs)==40, 'unexpected reference slots')
    distinct([r['id'] for r in refs], 'reference ID')
    distinct([r['file']['path'].lower() for r in refs], 'reference path')
    files = []
    for r in refs:
        require(r['file']['mediaType']=='image/svg+xml' and r['file']['path'].endswith('.svg'), 'expected SVG')
        files.append(file_path(r['file']['path']))
        if final:
            require(r['name'].strip() and r['description'].strip(), 'describe '+r['id'])
    for font in d['typography']['fonts']:
        files.extend(file_path(font[k]['path']) for k in ('file','licenseFile'))
    c = d['color']
    roles = distinct(c['roles'], 'role')
    distinct([p['id'] for p in c['palettes']], 'palette ID')
    for p in c['palettes']:
        pigments = distinct([v['id'] for v in p['pigments']], 'pigment ID')
        require(pigments and set(p['priority']) <= pigments and set(p['semanticAssignments']) <= roles
                and set(p['semanticAssignments'].values()) <= pigments, 'check pigment assignments '+p['id'])
    m = d['motion']
    require(min(m['coordinateSpace'][k] for k in ('width','height'))>0, 'motion field needs positive dimensions')
    for rows in (m['catalog'], d['effects']):
        distinct([v['id'] for v in rows], 'motion or effect ID')
    for scene in m['catalog']:
        require(scene['durationMs']>0 and scene['cadence']>=0 and 0<=scene['reducedProgress']<=1, 'invalid timing')
        subjects = distinct([s['id'] for s in scene['subjects']], 'subject')
        for track in scene['sequence']:
            require(track['subject'] in subjects and track['keyframes'], 'invalid motion track')
            last = 0
            for key in track['keyframes']:
                require(last<=key['progress']<=1 and key['easing'] in m['easing'], 'invalid motion keyframe')
                last = key['progress']
    if final:
        require(all(d[k].strip() for k in ('name','id','revision','description')), 'complete theme identity first')
        require(roles and c['palettes'] and d['geometry']['intent'].strip() and d['typography']['intent'].strip(),
                'supply palette, roles, geometry and type intent')
        for f in files:
            require(f.is_file() and f.stat().st_size and (ROOT/'theme') in f.resolve().parents, 'missing local asset '+str(f))
    return d


def render():
    spec = read('art/rules.json')
    validate(spec, read('schemas/art.schema.json'), 'art')
    base = read('guidance/foundation/rules.json')
    required = ['art/rules.json','theme/definition.json','theme/design.md','foundation/profile.json',
                'guidance/foundation/rules.json','schemas/theme-definition.schema.json','schemas/art.schema.json']
    policies = [dict(hex='Keep the portable authoring files together.', required_files=required,
                     **{'in':['./*']})]
    general = []

    def add(title, text, tags, why):
        require(0<len(title.strip())<=300 and 0<len(text.strip())<=100000, 'invalid title or body')
        require(len(tags)<=64 and all(0<len(t.strip())<=100 and not t.strip().startswith(('-', '!')) for t in tags),
                'invalid tags for '+title)
        general.append(dict(title=title, body=text, tags=tags))
        policies.append({'hex':text, 'in':['./art/**','./theme/**'], 'why':why, 'level':'warn'})

    for rule in base:
        add(rule['id'], rule['text'], ['foundation',rule['module']], rule['rationale'])
    for group, fields in spec.items():
        if group=='rules':
            continue
        for field, value in fields.items():
            if value.strip():
                add(group+' / '+field, value, ['direction',group], 'Authored direction for '+field)
    for r in spec['rules']:
        text = r['body'].strip()
        require(text and r['title'].strip(), 'custom rules need title and body')
        for field in ('when','avoid','verify','fallback','evidence'):
            if r[field].strip():
                text += '\n'+field.capitalize()+' — '+r[field]
        add(r['title'],text,['custom']+r['tags'],r['why'].strip() or r['title'])
    distinct([r['title'] for r in general], 'Hex title')
    return {'hexes/general/theme.yaml':dump({'hexes':general}),
            'hexes/contract.yaml':dump({'contract':'open-clank-hexes/v2','hexes':policies})}, len(general)-len(base)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['check','build','finish'])
    args = parser.parse_args()
    output, count = render()
    if args.command=='build':
        for path, content in output.items():
            p = ROOT/path
            require(not p.is_symlink() and ROOT in p.resolve().parents, 'unsafe output')
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(content)
    for path, content in output.items():
        require((ROOT/path).read_bytes()==content, 'stale '+path+' - run build')
    d = definition(args.command=='finish')
    if args.command=='finish':
        with (ROOT/'theme/definition.built.json').open('xb') as f:
            f.write(dump(d))
        print('Created theme/definition.built.json')
    else:
        print('Draft structure and Hexes OK. Authored entries:', count, 'Full theme completion is separate.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, OverflowError) as error:
        sys.exit('Theme error: '+str(error))
