"""Sample interception opportunities for a straight rolling pass."""
import math
from football_lab import rolling_pass

def interception_risk(origin, target, defenders, deceleration=1.5, arrival_speed=2.0, step=0.05):
    if any(len(p)!=2 or not all(math.isfinite(x) for x in p) for p in (origin,target)):
        raise ValueError("Expected finite planar coordinates")
    if not math.isfinite(step) or step <= 0:
        raise ValueError("Invalid sampling step")
    distance = math.dist(origin,target)
    if distance == 0:
        raise ValueError("Pass must have nonzero length")
    ball = rolling_pass(distance,deceleration,arrival_speed)
    duration = ball["travel_seconds"]
    if duration/step > 100000:
        raise ValueError("Sampling budget exceeded")
    risks = []
    for i,(position,speed,reaction,radius) in enumerate(defenders):
        if len(position)!=2 or not all(math.isfinite(x) for x in (*position,speed,reaction,radius)) or min(speed,reaction,radius)<0:
            raise ValueError("Invalid defender parameters")
        for j in range(math.ceil(duration/step)+1):
            t = min(j*step,duration)
            fraction = min(1,(ball["launch_mps"]*t-.5*deceleration*t*t)/distance)
            point = tuple(a+(b-a)*fraction for a,b in zip(origin,target))
            reach = radius+speed*max(0,t-reaction)
            if math.dist(position,point)<=reach:
                risks.append({"defender_index":i,"time_seconds":t,"point":point})
                break
    return {"clear":not risks,"risks":sorted(risks,key=lambda r:r["time_seconds"]),**ball}
