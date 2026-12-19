# Experimental pass selection

Import `rank_passes` from `pass_selection`. Example: `rank_passes((0,0), [((10,0),(0,0)), ((0,10),(0,0))], [(5,0)])`.

Receivers are pairs of position and velocity. The result ranks clear lanes first, then fewer nearby defenders, shorter travel time and original receiver index. Candidates exceeding the launch-speed limit are excluded. Defenders are static; this is not a dynamic interception model or a complete tactical decision system.
