# Point Cloud Dashboard - Setup & Run Guide

## Quick Start (Recommended)

### Option 1: PowerShell Scripts (Easiest)

**1. Start Backend:**
```powershell
cd d:\dashborad_las
.\run_backend.ps1
```
This will:
- Create virtual environment if needed
- Install all dependencies
- Create output directories
- Start the FastAPI server on http://localhost:8010

**2. In a new terminal, start Frontend:**
```powershell
cd d:\dashborad_las\frontend
.\run_frontend.ps1
```
This will:
- Install Node.js dependencies if needed
- Start Vite dev server on http://localhost:3010
- Proxy API calls to backend

---

## Manual Setup (If PowerShell scripts don't work)

### Backend Setup

**1. Open PowerShell in d:\dashborad_las**

**2. Create and activate virtual environment:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**3. Install dependencies:**
```powershell
pip install --upgrade pip
pip install fastapi uvicorn laspy numpy python-multipart scipy Pillow pyproj
```

**4. Create directories:**
```powershell
New-Item -ItemType Directory -Force -Path backend\uploads
New-Item -ItemType Directory -Force -Path backend\converted
New-Item -ItemType Directory -Force -Path backend\dtm_outputs
```

**5. Run backend:**
```powershell
cd backend
python main.py
```

Expected output:
```
==========================================
🚀 FastAPI Backend Server Starting...
📍 Running at http://127.0.0.1:8010
📍 API Documentation at http://127.0.0.1:8010/docs
==========================================
```

---

### Frontend Setup

**1. Open PowerShell in d:\dashborad_las\frontend**

**2. Install dependencies:**
```powershell
npm install
```

**3. Fix vite.config.js (if not already done):**
The proxy should point to `http://localhost:8010` (not 127.0.0.1)

**4. Start dev server:**
```powershell
npm run dev
```

Expected output:
```
  VITE v4.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3010/
  ➜  press h to show help
```

---

## Troubleshooting

### Backend won't start
```powershell
# Check Python version
python --version  # Should be 3.8 or higher

# Try installing with rasterio separately
pip install rasterio --no-cache-dir

# Run with verbose logging
cd backend
python -u main.py
```

### Frontend won't connect to backend
1. Make sure backend is running on http://localhost:8010
2. Check vite.config.js has correct proxy target
3. Clear browser cache (Ctrl+Shift+Delete)
4. Check browser console for errors

### Port already in use
```powershell
# Find process using port 8010
netstat -ano | findstr :8010

# Kill process (replace PID)
taskkill /PID <PID> /F

# For port 3010
netstat -ano | findstr :3010
taskkill /PID <PID> /F
```

### Module import errors
```powershell
# Verify virtual environment is active (should see (.venv) prompt)
pip list  # Should show installed packages

# If missing packages:
pip install laspy scipy rasterio
```

---

## Testing the Setup

1. **Backend is running?**
   Visit: http://localhost:8010/
   
   Should see JSON response:
   ```json
   {
     "status": "running",
     "message": "Point Cloud DTM & Hydro Analysis API",
     "endpoints": {...}
   }
   ```

2. **Frontend is running?**
   Visit: http://localhost:3010/
   
   Should see the Point Cloud Dashboard UI

3. **API connected?**
   Open browser DevTools (F12) → Network tab
   Try uploading a file - should see /api/upload request

---

## File Structure

```
d:\dashborad_las\
├── backend/
│   ├── main.py                 # FastAPI server
│   ├── dtm_generator.py        # DTM generation logic  
│   ├── hydro_generator.py      # Hydrology analysis
│   ├── requirements.txt        # Python dependencies
│   ├── uploads/                # File uploads
│   ├── converted/              # Converted LAS files
│   └── dtm_outputs/            # Generated DTM output
├── frontend/
│   ├── src/
│   │   └── App.jsx            # Main React component
│   ├── vite.config.js         # Vite + proxy config
│   ├── package.json           # Node dependencies
│   └── (other React files)
├── run_backend.ps1            # Backend startup script
├── run_frontend.ps1           # Frontend startup script
└── (other files)
```

---

## Port Reference

- **Backend API**: http://localhost:8010
- **Frontend App**: http://localhost:3010
- **API Docs**: http://localhost:8010/docs (Swagger UI)

---

## Key Features

- 📤 Upload LAS/LAZ point cloud files
- 🗺️ Visualize 3D point clouds
- 🏔️ Generate DTM (Digital Terrain Model)
- 💧 Hydrology analysis (slope, flow accumulation, TWI)
- 🎨 Color-coded visualization layers
- 📥 Download generated DTM/GeoTIFF files

---

For more help, check the browser console (F12) or backend terminal for error messages.
