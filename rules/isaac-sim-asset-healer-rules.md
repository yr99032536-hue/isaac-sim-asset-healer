# Isaac Sim Asset Healer Rules

## Execution

1. Produce GUI Script Editor snippets by default.
2. Do not use MCP `execute_script` for scene creation.
3. Keep generated code ASCII-only.

## Asset Safety

4. Inventory must be real. Do not hallucinate USD or USDC filenames.
5. Use bundle-safe lookup: `asset_root/folder_name/folder_name`.
6. Delete the target root prim before rebuilding.
7. Apply collision APIs to generated geometry and referenced mesh children.

## Geometry

8. Use meters as the coordinate unit.
9. Store corner points, wall segments, doorway gaps, floor slabs, windows, and placements as data.
10. Compute wall centers and lengths from start/end points.
11. Represent non-rectangular footprints with multiple outer wall segments.
12. Split each doorway wall into exactly two pieces and leave the full-height doorway open.
13. Keep floor slabs continuous and aligned without XY overlap.
14. Validate all wall segments are axis-aligned.
15. Detect duplicate or overlapping wall definitions before code output.

## Navigation

16. Preserve a `1.5m` robot spawn deadzone around `(0, 0, 0)`.
17. Preserve at least `1.5m` clearance at every doorway and transition edge.
18. Avoid furniture placement that narrows primary routes below robot-safe clearance.
19. Keep furniture inside the wall envelope.

## Visual Defaults

20. Use toned colors: wall `(0.70, 0.70, 0.70)`, floor `(0.60, 0.45, 0.25)`, exterior floor `(0.18, 0.20, 0.25)`.
21. Add a light and frame the camera when possible.
