import laspy
import os

file_path = "uploads/67169_5NKR_CHAKHIRASINGH.copc.laz"
output_path = "test_standard.las"

if not os.path.exists(file_path):
    print("File not found")
    exit(1)

try:
    with laspy.open(file_path) as f:
        header = f.header
        print(f"Original Header: version={header.version}, format={header.point_format}")
        print(f"VLRs count: {len(header.vlrs)}")
        for vlr in header.vlrs:
            print(f"VLR: {vlr.user_id}, id={vlr.record_id}")
            
        # Try to create a clean header
        clean_header = laspy.LasHeader(version=header.version, point_format=header.point_format)
        clean_header.offsets = header.offsets
        clean_header.scales = header.scales
        # Copy other essential things if needed, but for now let's see if this works
        
        with laspy.open(output_path, mode="w", header=clean_header) as writer:
            print("Successfully opened writer with clean header")
            # Just write 100 points to test
            points = f.read_points(100)
            writer.write_points(points)
            print("Successfully wrote 100 points")

    os.remove(output_path)
    print("Test passed")
except Exception as e:
    print(f"Test failed: {e}")
    import traceback
    traceback.print_exc()
