"""Šeiić Salih 0057003943 -> Šehić (the user's word, 2026-12-04). python sehic_write.py <root>"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
cf = Path(sys.argv[1]) / 'corrections.json'
raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
nid = max(c['id'] for c in C if c['id'] < 322000) + 1
assert nid < 321000, nid
assert not any(c.get('link_id') == '0057003943' or c.get('merge_id') == '0057003943' for c in C)
C.append({'id': nid, 'action': 'edit', 'soldier_id': '0057003943', 'fields': {'last_name': 'Šehić'},
          'reason': 'OCR error in the surname: "Šeiić" for Šehić (the retyped page prints ШЕИИИ, its ИИ the book\'s ИЋ and the '
                    'middle И a broken Х; the user\'s reading, 2026-12-04)'})
# the lead's nit: 319650's text still opened with the scan's stray "). "
for c in C:
    if c['id'] == 319650:
        assert c['fields']['additional_info'].startswith('). '), c['fields']['additional_info'][:10]
        c['fields']['additional_info'] = c['fields']['additional_info'][3:]
        c['reason'] = c['reason'].replace('"Brigadp"', 'a stray ")." opening the text, "Brigadp"')
cf.write_text(json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
print('written', nid)
