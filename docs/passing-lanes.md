# Passing lane analysis

`analyze_lane((0,0),(10,0),[(5,1),(5,4)])` reports defenders within 1.5 meters of the finite pass segment. Coordinates are in meters. The radius is configurable. This is a static geometric risk indicator, not a time-based interception prediction; it does not model defender movement or reaction time.
