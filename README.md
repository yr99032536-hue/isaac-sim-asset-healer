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

Standalone generated scripts should be run with the Isaac Sim Python interpreter:

```bash
/home/iy/miniconda3/envs/isaacsim-5.1/bin/python generated_scene.py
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
