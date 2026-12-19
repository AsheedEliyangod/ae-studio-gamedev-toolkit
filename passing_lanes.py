"""Geometric defender proximity to a straight passing lane."""
import math

def analyze_lane(origin, target, defenders, radius=1.5):
    defenders = list(defenders)
    if any(len(p)!=2 or not all(math.isfinite(x) for x in p) for p in [origin,target,*defenders]):
        raise ValueError("Expected finite planar coordinates")
    if not math.isfinite(radius) or radius <= 0:
        raise ValueError("Radius must be positive and finite")
    dx,dy = target[0]-origin[0],target[1]-origin[1]
    length2 = dx*dx+dy*dy
    if length2 == 0:
        raise ValueError("Pass must have nonzero length")
    risks = []
    for i,(x,y) in enumerate(defenders):
        t = max(0,min(1,((x-origin[0])*dx+(y-origin[1])*dy)/length2))
        distance = math.hypot(x-origin[0]-t*dx,y-origin[1]-t*dy)
        if distance <= radius:
            risks.append({"defender_index":i,"clearance_m":distance,"lane_fraction":t})
    risks.sort(key=lambda r:r["lane_fraction"])
    return {"clear":not risks,"length_m":math.sqrt(length2),"risks":risks}
