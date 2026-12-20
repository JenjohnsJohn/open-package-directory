import json
import sys
import urllib.request
from urllib.parse import quote
from pathlib import Path
from datetime import datetime, timezone

def version(row):
    name = quote(row['name'], safe='')
    registry = row['registry']
    routes = {
        'pypi': ('https://pypi.org/pypi/'+name+'/json','info'),
        'npm': ('https://registry.npmjs.org/'+name+'/latest',None),
        'pub': ('https://pub.dev/api/packages/'+name,'latest')
    }
    if registry not in routes:
        return None
    url, key = routes[registry]
    with urllib.request.urlopen(url,timeout=8) as response:
        payload = json.load(response)
    return (payload[key] if key else payload)['version']

def unique(rows):
    seen = {}
    for row in rows:
        key = row['registry'], row['name']
        if key in seen:
            seen[key]['categories'].append(row['category'])
        else:
            seen[key] = dict(row, categories=[row['category']])
    return list(seen.values())

def build(refresh=False):
    items = unique(json.loads(Path('packages.json').read_text()))
    cache = Path('versions.json')
    versions = json.loads(cache.read_text()) if cache.exists() else {}
    errors = []
    for row in items:
        key = row['registry']+'/'+row['name']
        if refresh:
            try:
                value = version(row)
                if value:
                    versions[key] = dict(version=value, checked=datetime.now(timezone.utc).isoformat())
            except Exception as exc:
                errors.append((key,str(exc)))
        row.update(versions.get(key,{}))
    if refresh:
        cache.write_text(json.dumps(versions,indent=2))
    data = json.dumps(items,ensure_ascii=True).replace('<',r'\u003c')
    Path('index.html').write_text(Path('template.html').read_text().replace('DATA_HERE', data))
    print(len(items), 'distinct packages.', len(errors), 'refresh failures', errors)
    return errors

if __name__ == '__main__':
    sys.exit(bool(build('--refresh' in sys.argv)))
