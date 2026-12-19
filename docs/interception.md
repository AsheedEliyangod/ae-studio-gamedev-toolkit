# Experimental interception model

Import `interception_risk` from `interception`. Defender records contain position (meters), maximum running speed (m/s), reaction delay (seconds), and reach radius (meters). The solver samples the rolling ball trajectory and tests expanding defender reach circles. It assumes instantaneous acceleration after reaction, ignores obstacles and may miss contacts between samples. This is a conservative reachability approximation, not a calibrated match simulation.
