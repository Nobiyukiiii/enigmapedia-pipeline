import json
with open('d:/Video/proyek_molasses/input/segments.json', 'r', encoding='utf-8') as f:
    segs = json.load(f)
for i, s in enumerate(segs):
    print(f"{i+1:02d}. [{s['start']:05.2f}s - {s['end']:05.2f}s] {s['text']}")
