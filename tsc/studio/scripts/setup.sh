#!/bin/bash
# installs what the engine needs. Blender's Python module (bpy) must match your Python version (bpy 5.x = Python 3.13, 4.5 = 3.11)
B=""; pip --version | grep -q pip && pip install --help | grep -q break-system-packages && B="--break-system-packages"
pip install $B -q numpy scipy numba opencv-python-headless OpenEXR skia-python pillow soundfile || echo "PIP PROBLEM: this session may not be allowed to reach pypi.org"
python3 -c "import bpy" 2>/dev/null || pip install $B -q bpy || pip install $B -q bpy --extra-index-url https://download.blender.org/pypi/ || echo "BPY PROBLEM: no bpy wheel for $(python3 -V). Look for another python3.x on this machine, or allow download.blender.org"
# bpy needs a few system graphics libraries even without a screen
python3 -c "import bpy" 2>&1 | grep -q 'lib.*\.so' && { (sudo -n true 2>/dev/null && S=sudo; $S apt-get update -q; $S apt-get install -y -q libx11-6 libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 libice6 libgl1 libegl1) || echo 'SYSTEM LIBRARIES MISSING for bpy'; }
command -v ffmpeg >/dev/null || (apt-get install -y -q ffmpeg || echo "FFMPEG MISSING")
python3 - <<'E'
import importlib
for m in('bpy','skia','cv2','OpenEXR','numba','scipy','soundfile','PIL'):
    try:importlib.import_module(m);print('ok  ',m)
    except Exception as e:print('MISSING',m,repr(e)[:90])
E
ffmpeg -version 2>/dev/null | head -1
