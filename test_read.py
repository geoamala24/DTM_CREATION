import laspy
import numpy as np
import os
import time

file_path = "uploads/67169_5NKR_CHAKHIRASINGH.copc.laz"
if not os.path.exists(file_path):
    print(f"File {file_path} not found")
    exit(1)

try:
    print(f"Opening {file_path}...")
    start_time = time.time()
    with laspy.open(file_path) as f:
        print(f"Header version: {f.header.version}")
        print(f"Point count: {f.header.point_count}")
        las = f.read()
        print(f"Read {len(las.points)} points in {time.time() - start_time:.2f}s")
        points = np.vstack((las.x, las.y, las.z)).transpose()
        print(f"Extracted coordinates. Shape: {points.shape}")
        
        subsample = 15000
        if len(points) > subsample:
            idx = np.random.choice(len(points), subsample, replace=False)
            points_sub = points[idx]
            print(f"Subsampled to {subsample} points")
        
        centroid = np.mean(points, axis=0)
        print(f"Centroid: {centroid}")
        
except Exception as e:
    print(f"FAILED with error: {e}")
    import traceback
    traceback.print_exc()
