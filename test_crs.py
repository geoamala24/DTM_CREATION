import laspy
import numpy as np
import os
import pyproj

file_path = "uploads/67169_5NKR_CHAKHIRASINGH.copc.laz"
log_path = "crs_log.txt"

with open(log_path, "w") as log:
    def log_print(msg):
        print(msg)
        log.write(str(msg) + "\n")

    if not os.path.exists(file_path):
        log_print(f"File {file_path} not found")
        exit(1)

    try:
        with laspy.open(file_path) as f:
            header = f.header
            log_print(f"Header: Version={header.version}, Format={header.point_format.id}")
            log_print(f"VLRs ({len(header.vlrs)}):")
            for vlr in header.vlrs:
                log_print(f"  User: {vlr.user_id}, Record: {vlr.record_id}")
            
            # Points sample
            las = f.read_points(5)
            log_print(f"Sample Points (X, Y, Z):")
            for i in range(len(las.x)):
                log_print(f"  {las.x[i]}, {las.y[i]}, {las.z[i]}")
            
            # CRS Detection
            try:
                crs = header.parse_crs()
                if crs:
                    log_print(f"CRS Name: {crs.name}")
                    log_print(f"CRS Info: {crs}")
                    log_print(f"Is Projected: {crs.is_projected}")
                else:
                    log_print("No CRS found via parse_crs()")
            except Exception as crs_err:
                log_print(f"CRS Parse Error: {crs_err}")
                
    except Exception as e:
        log_print(f"General Error: {e}")
        import traceback
        log.write(traceback.format_exc())
