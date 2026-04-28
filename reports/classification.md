# Classification

Source material:

- `/home/iy/Downloads/isaac-asset.md`

## Rules

Rules are invariant constraints that every generated Isaac Sim snippet must obey:

- No MCP scene execution.
- ASCII-only generated Python code.
- Real local asset inventory only.
- Bundle-safe asset paths.
- Root prim cleanup before rebuild.
- Data-driven geometry from tables.
- Doorway two-split pattern.
- Non-rectangular outer footprint preservation.
- Navigation clearance.
- Collision API application.
- Post-build validation.

## Workflow

Workflow is the ordered process:

1. Calibrate scale.
2. Extract topology tables.
3. Validate geometry and navigation.
4. Generate Script Editor Python.
5. Report assumptions and skipped assets.

## Skill

The skill is the reusable Codex behavior in:

- `skills/isaac-sim-asset-healer/SKILL.md`

It tells Codex when to activate this plugin and what output shape to produce.

## Templates

Templates are implementation starters, not rules:

- `templates/script_editor_scene_template.py`
- `templates/standalone_simulation_app_template.py`

## Execution Modes

### Script Editor Mode

Use when Isaac Sim is already open and the user wants to paste code into the GUI.

### Standalone SimulationApp Mode

Use when the user wants Isaac Sim to open and execute the scene builder automatically. This mode runs a normal Python file with the Isaac Sim Python interpreter and starts Kit through `SimulationApp`.

## Deleted Old Components

Removed old Claude memory fragments:

- `isaac_asset_paths.md`
- `isaac_sim_rules.md`
- `isaac_sim_skills.md`
- `isaac_sim_workflow.md`
