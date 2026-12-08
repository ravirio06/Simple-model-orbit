# Milestone 4 — A Simple Model Orbit

Live clip evidence & interactive 3D inspector: **https://ravirio06.github.io/Simple-model-orbit-github/**

## Pass Checklist Coverage
1. **Scene & `Orbit` Empty (`create_orbit_project.py`):** Locates the named `Orbit` empty (or builds the model, ground, and `Orbit` rig with parented camera).
2. **Z-Rotation Keyframes:** Keyframes `Orbit.rotation_euler.z` at Frame `1` (`0°`) and Frame `121` (`360°`).
3. **Linear Interpolation (`1–120`):** Sets all rotation F-curve keyframe points to `LINEAR` (`3.0°/frame` at `24 fps`) and renders frames `1–120` for a seamless constant-speed loop.
4. **Clip & Source Evidence:** Playable low-resolution WebM clip (`docs/orbit_clip.webm`) and Blender Python source (`create_orbit_project.py`).

## Run in Blender 4.5 LTS
1. Open Blender and switch to the **Scripting** workspace.
2. Open `create_orbit_project.py` and click **Run Script**.
3. Saves `simple_model_orbit.blend` and renders `simple_model_orbit_clip.mp4`.
