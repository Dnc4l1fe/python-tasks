def uppercase_filenames(node):
    if node['type'] == 'file':
        node['name'] = node['name'].upper()   
    if node.get('type') == 'directory' and node.get('children'):
        for child in node['children']:
            uppercase_filenames(child)

tree = {
    'name': '/',
    'meta': {},
    'type': 'directory',
    'children': [
        {
            'name': 'eTc',
            'meta': {},
            'type': 'directory',
            'children': [
                {
                    'name': 'NgiNx',
                    'meta': {'size': 4000},
                    'type': 'directory',
                    'children': [],
                },
                {
                    'name': 'CONSUL',
                    'meta': {},
                    'type': 'directory',
                    'children': [
                        {
                            'name': 'config.json',
                            'type': 'file',
                        },
                    ],
                },
            ],
        },
        {'name': 'hosts', 'type': 'file', 'meta': {}},
    ],
}

uppercase_filenames(tree)

import json
print(json.dumps(tree, indent=2, ensure_ascii=False))
