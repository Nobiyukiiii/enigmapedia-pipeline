import json
from pathlib import Path

proj = Path(r"d:\Video\VOC\VOC_Comic_History")
world = json.loads((proj / "world-50m.json").read_text(encoding="utf-8"))

# Keep Nusantara + surrounding SE Asia (IDN, MYS, SGP, BRN, TLS, PHL, THA, PNG, AUS)
# world-atlas countries-50m uses ISO numeric IDs as strings or properties.name
keep_names = {
    "Indonesia", "Malaysia", "Singapore", "Brunei", "Timor-Leste",
    "Papua New Guinea", "Philippines", "Thailand", "Vietnam", "Cambodia", "Australia"
}

geoms = world["objects"]["countries"]["geometries"]
kept = [g for g in geoms if g.get("properties", {}).get("name") in keep_names]
world["objects"]["countries"]["geometries"] = kept

# Also remove 'land' object if present to keep file compact
if "land" in world["objects"]:
    del world["objects"]["land"]

out = proj / "nusantara.json"
out.write_text(json.dumps(world, separators=(",", ":")), encoding="utf-8")
print(f"Kept {len(kept)} countries -> {out} ({out.stat().st_size // 1024} KB)")
