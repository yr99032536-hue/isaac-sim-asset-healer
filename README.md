# Isaac Sim Asset Healer

Codex plugin for generating safe Isaac Sim 5.1 scene-building Python.

## Features

- GUI Script Editor snippet generation
- Standalone `SimulationApp` runner generation
- No MCP `execute_script` dependency
- ASCII-only generated Python guidance
- Root prim cleanup before rebuild
- Data-driven wall, floor, doorway, window, and furniture tables
- Collision API application for generated obstacles
- Doorway, navigation, and wall-clearance rules

## Usage

Install or reference this plugin from Codex, then ask it to create or review Isaac Sim scene-generation scripts.

Activate the Isaac Sim Python environment first, or set `ISAAC_PYTHON` to the
absolute path of its Python executable or `python.sh` wrapper. From the folder
containing the generated script, run

```bash
"${ISAAC_PYTHON:-python}" generated_scene.py
```

Script Editor snippets can be pasted into Isaac Sim's GUI Script Editor.

## Project Layout

```text
.codex-plugin/plugin.json
skills/
rules/
workflows/
templates/
reports/
```

## Notes

This plugin is designed for Isaac Sim 5.1 workflows where MCP transport may be unreliable. It generates code that users can run locally through Isaac Sim's GUI or standalone Python runtime.
