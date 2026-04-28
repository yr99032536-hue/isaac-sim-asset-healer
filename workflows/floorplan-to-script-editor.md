# Floor Plan To Isaac Sim Workflow

## 1. Calibrate

- Read dimensions from the image or ask the user for scale.
- Set the coordinate origin, usually the center of the footprint.
- Convert all measurements to meters.

## 2. Extract Tables

Create these four required tables before code generation:

- Corner Points Table
- Wall Segments Table
- Doorway Table
- Floor Slabs Table

Optional tables:

- Window Table
- Asset Inventory Table
- Furniture Placement Table
- Node Edge Table

## 3. Validate

- Axis alignment
- Duplicate walls
- Door gap width
- Door clearance
- Spawn deadzone
- Floor slab continuity
- Asset file existence

## 4. Generate

Generate one of these Python outputs:

- Script Editor snippet for manual paste into an already open Isaac Sim GUI.
- Standalone `SimulationApp` runner for automatic GUI launch and scene creation.

Both forms contain:

- Imports
- Constants
- Data tables
- Helper functions
- Cleanup
- Floor, wall, door, window, furniture, and asset creation
- Collision application
- Camera framing
- Final validation prints

Standalone runners must start Isaac Sim first:

```python
from isaacsim import SimulationApp
simulation_app = SimulationApp({"headless": False})
```

Then import `omni`, `pxr`, and build the scene. Keep the app alive with `simulation_app.update()`.

## 5. Report

Report what was created, what was skipped, and any assumptions.
