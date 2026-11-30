import json

with open(r'd:\Video\proyek_doorway_effect\proyek.json', encoding='utf-8') as f:
    d = json.load(f)

for i, s in enumerate(d['adegan']):
    t_list = [f"{t['id']} x={t.get('x',0)} y={t.get('y',0)}" for t in s.get('tokoh', [])]
    kam = s.get('kamera', {}).get('awal', {})
    ger = [g.get('jenis') for g in s.get('kamera', {}).get('gerak', [])]
    print(f"Adegan {i+1:2d}: {s.get('latar'):12s} | Tokoh: {str(t_list):30s} | Kam awal: {str(kam):25s} | Gerak: {ger}")
