import laspy
import os

file_path = "uploads/67169_5NKR_CHAKHIRASINGH.copc.laz"

if os.path.exists(file_path):
    with laspy.open(file_path) as f:
        header = f.header
        for vlr in header.vlrs:
            if vlr.user_id == "LASF_Projection" and vlr.record_id == 2112:
                print(f"WKT Found: {vlr.string}")
else:
    print("File not found")
