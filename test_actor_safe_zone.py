import sys, os
sys.path.insert(0, r'd:\Video\.agents\skills\stikman-cerita\scripts')
from film import Film
import numpy as np

projdir = r'd:\Video\proyek_doorway_effect'
F = Film(projdir)

print(f"Canvas size: {F.W}x{F.H}")
safe_min_x = F.W * 0.08  # ~86 px
safe_max_x = F.W * 0.92  # ~994 px
safe_min_y = F.H * 0.08  # ~153 px
safe_max_y = F.H * 0.92  # ~1766 px

all_good = True
for idx, s in enumerate(F.scenes):
    times = [s.start + 0.1, s.start + s.dur * 0.5, s.end - 0.1]
    for t_abs in times:
        t_rel = t_abs - s.start
        cam = s.cam_at(t_rel)
        k = cam.z * s.u
        ox = F.W / 2.0 - cam.x * k
        oy = F.H / 2.0 - cam.y * k
        
        for a in s.actors:
            st = a.state(t_rel)
            # Screen position of character center/base
            sx = ox + st['x'] * k
            sy = oy + st['y'] * k
            
            # Character dimensions in world coords:
            # Head center is at y - 350, head radius ~130
            # Head top is at y - 480
            # Feet are at y = 0
            # Width is ~200 (head + arms)
            head_top_y = oy + (st['y'] - 480) * k
            feet_bottom_y = oy + st['y'] * k
            char_left_x = ox + (st['x'] - 130) * k
            char_right_x = ox + (st['x'] + 130) * k
            
            # Check violation
            issues = []
            if head_top_y < safe_min_y:
                issues.append(f"head top ({head_top_y:.0f} < {safe_min_y:.0f})")
            if feet_bottom_y > safe_max_y:
                issues.append(f"feet bottom ({feet_bottom_y:.0f} > {safe_max_y:.0f})")
            if char_left_x < safe_min_x:
                issues.append(f"left ({char_left_x:.0f} < {safe_min_x:.0f})")
            if char_right_x > safe_max_x:
                issues.append(f"right ({char_right_x:.0f} > {safe_max_x:.0f})")
                
            if issues:
                all_good = False
                print(f"Adegan {idx+1:2d} (t={t_abs:.1f}s) {a.id}: {', '.join(issues)} | cam.z={cam.z:.2f}, cam.y={cam.y:.1f}")

if all_good:
    print("PERFECT! All actors are 100% within safe zone across all scenes!")
