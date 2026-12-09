#!/usr/bin/env python3
"""Add hreflang links to English pages that have a Spanish twin (from es_pairs.json). Safe to re-run."""
import os, json, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = 'https://www.hingewellco.com'
pairs = json.load(open(f'{R}/_build/es_pairs.json')); pairs['index'] = 'index'
for en, es in pairs.items():
    f = f'{R}/{en}.html'; s = open(f, encoding='utf-8').read()
    enu = S + '/' if en == 'index' else f'{S}/{en}.html'; esu = S + '/es/' if es == 'index' else f'{S}/es/{es}.html'
    tag = f'<!--hreflang--><link rel="alternate" hreflang="en" href="{enu}"><link rel="alternate" hreflang="es" href="{esu}"><link rel="alternate" hreflang="x-default" href="{enu}"><!--/hreflang-->'
    s = re.sub(r'<!--hreflang-->.*?<!--/hreflang-->', '', s)
    s, n = re.subn(r'(<link rel="canonical"[^>]*>)', r'\1' + tag.replace('\\', '\\\\'), s, count=1)
    assert n == 1, f
    open(f, 'w', encoding='utf-8').write(s); print('hreflang', en, '->', es)
