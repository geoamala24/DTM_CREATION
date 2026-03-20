import os
from docx import Document
from docx.shared import Pt, Inches

doc = Document()

# Title
title = doc.add_heading('Technical Q&A: DTM Generation and Analytical Tools', 0)
title.alignment = 1 # Center

# Q1
doc.add_heading('Q: Which libraries, modules, and packages are used here?', level=1)
doc.add_paragraph('Based on the backend code (specifically hydro_generator.py and the requirements.txt), here are the libraries used:')

doc.add_heading('Third-Party Packages (Libraries)', level=2)
p1 = doc.add_paragraph()
p1.add_run('numpy (np): ').bold = True
p1.add_run('The core library for scientific computing. Used heavily for array manipulations, DTM calculations (gradients, slopes, flow accumulation), and masking NoData values.')

p2 = doc.add_paragraph()
p2.add_run('scipy: ').bold = True
p2.add_run('Used for scientific and spatial computing. Specifically, scipy.ndimage is used for morphological reconstruction (e.g., ndimage.minimum_filter) and scipy.spatial (cKDTree) for distance querying.')

p3 = doc.add_paragraph()
p3.add_run('cv2 (OpenCV): ').bold = True
p3.add_run('A computer vision library used locally to find and draw contour lines for low-lying areas.')

p4 = doc.add_paragraph()
p4.add_run('matplotlib: ').bold = True
p4.add_run('Used to apply scientific color schemes (colormaps like plasma, YlGnBu, turbo) to raw data arrays for visualization layers.')

p5 = doc.add_paragraph()
p5.add_run('Pillow (PIL): ').bold = True
p5.add_run('Used to convert the generated RGBA numpy arrays into actual PNG image formats.')

p6 = doc.add_paragraph()
p6.add_run('laspy[lazrs]: ').bold = True
p6.add_run('A library for reading, modifying, and creating LAS/LAZ point cloud data formats.')

p7 = doc.add_paragraph()
p7.add_run('rasterio: ').bold = True
p7.add_run('Used for reading and writing geospatial raster data (like saving the final DTM GeoTIFFs).')

p8 = doc.add_paragraph()
p8.add_run('pyproj: ').bold = True
p8.add_run('Used for handling coordinate reference systems (CRS) and translating coordinate points.')

p9 = doc.add_paragraph()
p9.add_run('fastapi & uvicorn: ').bold = True
p9.add_run('Used to build and serve the high-performance backend REST API.')

doc.add_heading('Python Standard Library Modules', level=2)
p10 = doc.add_paragraph()
p10.add_run('io: ').bold = True
p10.add_run('Specifically io.BytesIO(), used to handle PNG image data entirely in memory so it can be sent directly as an API response.')


# Q2
doc.add_heading('Q: In frontend and backend which language is used and how do you install these hydrology and terrain tools?', level=1)
doc.add_heading('Languages Used', level=2)
doc.add_paragraph('Frontend: Built with JavaScript/React.js (using Vite and Node.js for package management).')
doc.add_paragraph('Backend: Built with Python (using the FastAPI framework).')

doc.add_heading('How to Install and Run', level=2)
doc.add_paragraph('The easiest way is to use the provided automated PowerShell scripts:')
p_script1 = doc.add_paragraph('1. Start the Backend Tools:\ncd d:\dashboard_las\n.\run_backend.ps1')
p_script1.style = 'Intense Quote'
doc.add_paragraph('This script automatically creates a Python virtual environment, installs all necessary packages (FastAPI, laspy, numpy, scipy, etc.), creates required folders, and starts the server.')

p_script2 = doc.add_paragraph('2. Start the Frontend Dashboard (in a new window):\ncd d:\dashboard_las\\frontend\n.\run_frontend.ps1')
p_script2.style = 'Intense Quote'
doc.add_paragraph('This downloads Node.js dependencies via npm install and starts the interface at http://localhost:3010.')


# Q3
doc.add_heading('Q: Are these analytical tools installed based on NumPy and SciPy?', level=1)
doc.add_paragraph('Yes, exactly. The terrain and hydrology analytical tools are built directly on top of NumPy and SciPy. Rather than relying on heavy off-the-shelf GIS software, the application calculates models (Flow Accumulation, Topographic Wetness Index, Slope) from scratch using the fundamental mathematical arrays provided by NumPy and the spatial filtering of SciPy.')


# Q4
doc.add_heading('Q: So the tools generated from NumPy and SciPy are not in QGIS or ArcGIS right?', level=1)
doc.add_paragraph('Yes, that is completely correct. The analytical tools in this codebase (hydro_generator.py and terrain_generator.py) are built completely independently from QGIS or ArcGIS. There are no dependencies on heavy GIS software installations, licenses, or their proprietary APIs (like arcpy or qgis.core).')
doc.add_paragraph('The developers implemented the geographical algorithms from scratch using standard mathematical logic via NumPy (for fast matrix math) and SciPy. This makes the application self-contained, fast, and completely free/open-source.')


# Q5
doc.add_heading('Q: What is the difference between modules and libraries, and which ones are used here?', level=1)
doc.add_paragraph('1. Module: A single Python file containing code. (e.g., hydro_generator.py, dtm_generator.py).')
doc.add_paragraph('2. Package: A directory containing multiple Python modules. (e.g., scipy.ndimage).')
doc.add_paragraph('3. Library: A broad term for a large, third-party collection of packages and modules installed via pip. (e.g., numpy, scipy, matplotlib).')
doc.add_paragraph('When you see `import numpy`, you are importing a Library. When you see `from scipy import ndimage`, you are importing the ndimage Package from the scipy Library. When `main.py` says `import hydro_generator`, it is importing a custom Module.')


# Q6
doc.add_heading('Q: For DTM generating, which libraries are used for processing the Simple Morphological Filter (SMRF) and what are the steps?', level=1)
doc.add_paragraph('The SMRF algorithm is implemented purely using numpy (to bin points into a 2D grid) and scipy.ndimage (which provides the core grey_erosion and grey_dilation morphological functions).')

doc.add_heading('Steps of the SMRF Algorithm:', level=2)
doc.add_paragraph('Step 1: Create a Minimum Elevation Surface Grid. The map is divided into a grid, and only the lowest elevation point for each cell is recorded using numpy, eliminating tree tops and roofs.')
doc.add_paragraph('Step 2: Fill Empty Cells. Gaps with no points are filled using Nearest Neighbor interpolation.')
doc.add_paragraph('Step 3: Multi-Scale Morphological Opening. The script applies Erosion (pulling cells down to match lowest neighbors to remove spikes/cars) followed by Dilation (pushing the surface back up to restore natural hills). This is done at 5 different scales.')
doc.add_paragraph('Step 4: Adaptive Thresholding. The remaining original points are compared against this smooth surface. The local slope is calculated to adjust the tolerance for steep hills.')
doc.add_paragraph('Step 5: Final Classification. If a point is close enough to the estimated smooth surface, it is classified as Ground. Everything else is discarded.')


# Q7
doc.add_heading('Q: What are the steps for creating a DTM?', level=1)
doc.add_paragraph('Step 1: Read the Point Cloud (laspy). Read the .las/.laz file and safely subsample it if there are more than 5 million points.')
doc.add_paragraph('Step 2: Detect Coordinate System. Read CRS metadata from the LAS header.')
doc.add_paragraph('Step 3: Reproject to Metric (pyproj). Translate points to a metric UTM projection to accurately calculate distances.')
doc.add_paragraph('Step 4: Voxel Grid Sampling. Apply a grid (e.g., 2x2m) and keep only the lowest point in each box to speed up processing.')
doc.add_paragraph('Step 5: Apply SMRF. Run the Simple Morphological Filter to classify and extract only the bare-earth ground points.')
doc.add_paragraph('Step 6: TIN Interpolation (scipy). Use SciPys griddata to build a Triangulated Irregular Network connecting all ground points, then measure it at exact 2m intervals to create the continuous uniform raster grid.')
doc.add_paragraph('Step 7: Fill NoData and Hydrology. Trim extrapolated edges, fill interior gaps, and flatten artificial puddles using hydrologic sink filling.')
doc.add_paragraph('Step 8: Save Data Products. Save the numerical grid as a GeoTIFF (rasterio), cache it as a .npy file, and generate a colored 3D-shaded preview image (matplotlib/PIL/cv2) for the frontend.')

# Q8
doc.add_heading('Q: What does cKDTree mean?', level=1)
doc.add_paragraph('cKDTree stands for C-optimized K-Dimensional Tree. It is a specialized data structure from the scipy.spatial module.')
doc.add_paragraph('It acts like a hyper-efficient filing cabinet for coordinates. Instead of using a slow loop to measure the distance from every DTM pixel to every original laser point (which would take hours), cKDTree organizes the points into a branching spatial tree.')
doc.add_paragraph('When the fast code needs to know if a DTM pixel is near real data or floating in empty space, cKDTree instantly ignores massive chunks of the map and finds the "nearest neighbor" in milliseconds, allowing the code to trim jagged edges off the DTM instantly.')


try:
    save_path = os.path.abspath('QA_DTM_Hydrology_System.docx')
    doc.save(save_path)
    print(f"Document explicitly saved at: {save_path}")
except Exception as e:
    print(f"Error saving document: {e}")
