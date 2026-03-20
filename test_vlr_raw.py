import laspy
import os

file_path = "uploads/67169_5NKR_CHAKHIRASINGH.copc.laz"

if os.path.exists(file_path):
    with laspy.open(file_path) as f:
        header = f.header
        for vlr in header.vlrs:
            if vlr.record_id == 2112:
                print(f"VLR 2112 found. User: {vlr.user_id}")
                # Try every possible data attribute
                data = None
                if hasattr(vlr, 'record_data'):
                    data = vlr.record_data
                elif hasattr(vlr, 'data'):
                    data = vlr.data
                
                if data:
                    print(f"Data length: {len(data)}")
                    print(f"Hex (first 100): {data[:100].hex()}")
                    try:
                        print(f"Decoded (UTF-8, first 100): {data[:100].decode('utf-8', errors='ignore')}")
                    except:
                        pass
                else:
                    print("No data attribute found.")
else:
    print("File not found")
