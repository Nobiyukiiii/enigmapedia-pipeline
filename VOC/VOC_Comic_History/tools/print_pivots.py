import json
piv = json.load(open(r"d:\Video\VOC\VOC_Comic_History\parts\pivots.json"))
for sh in ("voc", "nus", "uk"):
    print(f"=== {sh} ===")
    for k in ("0","4","5","6","7","8","9","10","11"):
        d = piv[sh][k]
        print(f"  {k}: size={d['size']} pins={d['pins'][:5]}")
