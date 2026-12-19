# Experimental passing prediction

From a repository checkout, import `predict` from `passing_prediction`. Example: `predict((0,0), (10,0), (0,1))`.

Coordinates are planar meters, velocity is meters per second. The sampled solver seeks a receiver meeting point with a constant-deceleration ball model. It returns None if no sample meets the tolerance. It does not model defenders, maximum kick speed, acceleration, offside or collisions. Sampling may miss solutions; this is not a production gameplay solver.
