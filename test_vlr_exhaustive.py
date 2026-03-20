import laspy
import os

file_path = "uploads/67169_5NKR_CHAKHIRASINGH.copc.laz"

if os.path.exists(file_path):
    with laspy.open(file_path) as f:
        header = f.header
        for i, vlr in enumerate(header.vlrs):
            if vlr.record_id == 2112 or "Projection" in vlr.user_id:
                print(f"VLR {i}: User={vlr.user_id}, ID={vlr.record_id}, Type={type(vlr)}")
                for attr in dir(vlr):
                    if not attr.startswith("__"):
                        try:
                            val = getattr(vlr, attr)
                            if not callable(val):
                                print(f"  {attr}: {val}")
                        except Exception as e:
                            print(f"  {attr}: Error reading: {e}")
else:
    print("File not found")
