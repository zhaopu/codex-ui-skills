"""Search the local design catalogue without installing anything or touching the project."""
import argparse
import json
from pathlib import Path
import re
import unicodedata

DB = Path(__file__).resolve().parent.parent / 'references' / 'catalog.json'


def terms(string):
    normalized = unicodedata.normalize('NFKC', string).casefold()
    return re.findall(r'[a-z0-9]+|[\u3400-\u9fff]+', normalized)


def score(row, query):
    name = terms(row['name'])
    tags = set(terms(row['tags']))
    chinese = row['zh'].split()
    if name == query or ' '.join(query) in chinese:
        return 200
    points = 0
    for word in query:
        if word in name:
            points += 22 if name[0] == word else 16
        elif word in tags:
            points += 8
        elif len(word) > 1 and word[0] >= '\u3400':
            # Prefer a specific phrase like 客户管理 over the catch-all 后台.
            generic = {'工作台', '管理系统', '订单管理', '后台', '官网'}
            best = max((1 if a in generic else len(a) for a in chinese if a in word), default=0)
            if best:
                points += 9 + min(best, 8) * 3
            elif any(word in a for a in chinese):
                points += 4
    return points


def search(rows, text, limit):
    query = terms(text)
    if not query:
        return []
    matches = [(score(row, query), row) for row in rows]
    matches.sort(key=lambda item: (-item[0], item[1].get('Status') == 'supplemental'))
    return [r for n, r in matches if n > 0][:limit]


def main():
    catalog = json.loads(DB.read_text(encoding='utf-8'))
    parser = argparse.ArgumentParser(description='按领域检索本地设计资料，支持中英文短词。')
    parser.add_argument('domain', choices=catalog)
    parser.add_argument('query', nargs='+', help='如 物流、客户列表、简体中文、focus')
    parser.add_argument('-n', '--limit', type=int, default=2, choices=range(1, 6))
    args = parser.parse_args()
    matches = search(catalog[args.domain], ' '.join(args.query), args.limit)
    if not matches:
        print('没有匹配项。换用简短的行业名、控件名或英文关键词，亦可直接沿用项目规范。')
    for row in matches:
        print(row['zh'].split()[0], '·', row['name'])
        for key, val in row.items():
            if key in ('zh', 'name', 'tags'):
                continue
            if isinstance(val, dict):
                val = '  '.join(f'{k} {v}' for k, v in val.items())
            print('  ' + key, '—', val)


if __name__ == '__main__':
    main()
