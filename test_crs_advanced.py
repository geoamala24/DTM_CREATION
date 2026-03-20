import laspy
import pyproj
import numpy as np
import os

def get_crs_from_header(header):
    """
    Tries to extract CRS from LAS/LAZ header VLRs.
    """
    # 1. Try laspy's built-in parser
    try:
        crs = header.parse_crs()
        if crs:
            return crs
    except:
        pass

    # 2. Manual WKT extraction (Record 2112)
    for vlr in header.vlrs:
        if vlr.record_id == 2112:
            print(f"DEBUG: Found VLR 2112. User ID: {vlr.user_id}")
            print(f"DEBUG: VLR type: {type(vlr)}")
            print(f"DEBUG: VLR dir: {dir(vlr)}")
            try:
                data = None
                # Try all possible attributes for raw data
                for attr in ['record_data', 'data', 'string', 'value', 'parsed_body']:
                    if hasattr(vlr, attr):
                        val = getattr(vlr, attr)
                        if val:
                            data = val
                            print(f"DEBUG: Found data in attribute '{attr}'")
                            break
                
                if data:
                    if isinstance(data, bytes):
                        wkt = data.decode('utf-8', errors='ignore').split('\0')[0]
                    else:
                        wkt = str(data).split('\0')[0]
                    
                    print(f"DEBUG: Extracted WKT: {wkt[:100]}...")
                    if wkt and any(k in wkt for k in ("PROJCS", "GEOGCS", "DATUM", "GEOGCRS")):
                        return pyproj.CRS(wkt)
            except Exception as e:
                print(f"Manual WKT parse failed: {e}")
                import traceback
                traceback.print_exc()

    return None

def transform_points(points, source_crs):
    """
    Transforms points from source_crs to EPSG:4326.
    """
    if not source_crs:
        return points, False
        
    try:
        transformer = pyproj.Transformer.from_crs(source_crs, "EPSG:4326", always_xy=True)
        # points is (N, 3)
        lon, lat, alt = transformer.transform(points[:, 0], points[:, 1], points[:, 2])
        return np.vstack((lon, lat, alt)).transpose(), True
    except Exception as e:
        print(f"Transformation failed: {e}")
        return points, False

# Test on the file
file_path = "uploads/67169_5NKR_CHAKHIRASINGH.copc.laz"
if os.path.exists(file_path):
    print(f"Checking {file_path}")
    with laspy.open(file_path) as f:
        crs = get_crs_from_header(f.header)
        print(f"Detected CRS: {crs}")
        if crs:
            las = f.read_points(100)
            pts = np.vstack((las.x, las.y, las.z)).transpose()
            transformed, success = transform_points(pts, crs)
            if success:
                print(f"Transformation success. First point: {transformed[0]}")
            else:
                print("Transformation failed.")
        else:
            print("No CRS detected.")
else:
    print(f"File not found: {file_path}")
