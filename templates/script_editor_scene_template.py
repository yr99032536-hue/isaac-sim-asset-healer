import os

import omni.kit.commands
import omni.usd
from pxr import Gf, Sdf, Usd, UsdGeom, UsdPhysics


ROOT_PATH = "/World/GeneratedScene"
WALL_H = 2.7
EXT_WALL_T = 0.20
INT_WALL_T = 0.10
FLOOR_T = 0.05
DOOR_W = 2.0

COLOR_WALL = (0.70, 0.70, 0.70)
COLOR_FLOOR = (0.60, 0.45, 0.25)
COLOR_EXT_FLOOR = (0.18, 0.20, 0.25)
COLOR_GLASS = (0.35, 0.62, 0.85)


stage = omni.usd.get_context().get_stage()


def reset_root():
    if stage.GetPrimAtPath(ROOT_PATH).IsValid():
        omni.kit.commands.execute("DeletePrims", paths=[ROOT_PATH])
    UsdGeom.Xform.Define(stage, ROOT_PATH)


def add_collision(prim):
    if prim and prim.IsValid() and not prim.HasAPI(UsdPhysics.CollisionAPI):
        UsdPhysics.CollisionAPI.Apply(prim)


def make_cube(name, position, scale, color, collision=True):
    path = f"{ROOT_PATH}/{name}"
    cube = UsdGeom.Cube.Define(stage, path)
    cube.CreateSizeAttr(1.0)
    cube.CreateDisplayColorAttr([Gf.Vec3f(*color)])
    xform = UsdGeom.Xformable(cube.GetPrim())
    xform.ClearXformOpOrder()
    xform.AddTranslateOp().Set(Gf.Vec3d(*position))
    xform.AddScaleOp().Set(Gf.Vec3f(*scale))
    if collision:
        add_collision(cube.GetPrim())
    return cube.GetPrim()


def make_segment(name, start, end, thickness, height, color):
    x1, y1 = start
    x2, y2 = end
    if abs(y1 - y2) < 1e-6:
        length = abs(x2 - x1)
        if length <= 0.01:
            return None
        position = ((x1 + x2) * 0.5, y1, height * 0.5)
        scale = (length, thickness, height)
    elif abs(x1 - x2) < 1e-6:
        length = abs(y2 - y1)
        if length <= 0.01:
            return None
        position = (x1, (y1 + y2) * 0.5, height * 0.5)
        scale = (thickness, length, height)
    else:
        raise ValueError(f"Segment is not axis aligned: {name}")
    return make_cube(name, position, scale, color, True)


def make_doorway_wall(name, start, end, gap_center, gap_width, thickness):
    x1, y1 = start
    x2, y2 = end
    half = gap_width * 0.5
    if abs(y1 - y2) < 1e-6:
        y = y1
        lo, hi = sorted([x1, x2])
        make_segment(f"{name}_A", (lo, y), (gap_center - half, y), thickness, WALL_H, COLOR_WALL)
        make_segment(f"{name}_B", (gap_center + half, y), (hi, y), thickness, WALL_H, COLOR_WALL)
    elif abs(x1 - x2) < 1e-6:
        x = x1
        lo, hi = sorted([y1, y2])
        make_segment(f"{name}_A", (x, lo), (x, gap_center - half), thickness, WALL_H, COLOR_WALL)
        make_segment(f"{name}_B", (x, gap_center + half), (x, hi), thickness, WALL_H, COLOR_WALL)
    else:
        raise ValueError(f"Doorway wall is not axis aligned: {name}")


def add_asset_reference(name, asset_root, folder_name, position, rotation_z=0.0, scale=(1.0, 1.0, 1.0)):
    file_path = os.path.join(asset_root, folder_name, folder_name)
    if not os.path.exists(file_path):
        print(f"Missing asset: {file_path}")
        return None
    prim_path = f"{ROOT_PATH}/{name}"
    if stage.GetPrimAtPath(prim_path).IsValid():
        omni.kit.commands.execute("DeletePrims", paths=[prim_path])
    prim = stage.DefinePrim(prim_path, "Xform")
    prim.GetReferences().AddReference(file_path)
    xform = UsdGeom.Xformable(prim)
    xform.ClearXformOpOrder()
    xform.AddTranslateOp().Set(Gf.Vec3d(*position))
    xform.AddRotateZOp().Set(float(rotation_z))
    xform.AddScaleOp().Set(Gf.Vec3f(*scale))
    for child in Usd.PrimRange(prim):
        if child.IsA(UsdGeom.Mesh):
            add_collision(child)
            if not child.HasAPI(UsdPhysics.MeshCollisionAPI):
                mesh_collision = UsdPhysics.MeshCollisionAPI.Apply(child)
                mesh_collision.CreateApproximationAttr().Set("boundingCube")
    return prim


def frame_camera():
    try:
        from isaacsim.core.utils.viewports import set_camera_view

        set_camera_view(
            eye=[0.0, -12.0, 10.5],
            target=[0.0, 0.0, 0.0],
            camera_prim_path="/OmniverseKit_Persp",
        )
    except Exception as exc:
        print(f"Camera framing skipped: {exc}")


reset_root()

# Replace these data tables with the extracted floor-plan data.
floor_slabs = []
wall_segments = []
doorways = []
windows = []
furniture = []

for item in floor_slabs:
    make_cube(item["name"], item["position"], item["scale"], item.get("color", COLOR_FLOOR), True)

for item in wall_segments:
    make_segment(item["name"], item["start"], item["end"], item["thickness"], WALL_H, COLOR_WALL)

for item in doorways:
    make_doorway_wall(item["name"], item["start"], item["end"], item["center"], item.get("width", DOOR_W), item["thickness"])

for item in windows:
    make_cube(item["name"], item["position"], item["scale"], COLOR_GLASS, False)

for item in furniture:
    make_cube(item["name"], item["position"], item["scale"], item["color"], True)

light = stage.DefinePrim(f"{ROOT_PATH}/Key_Light", "DistantLight")
light.CreateAttribute("inputs:intensity", Sdf.ValueTypeNames.Float).Set(650.0)

frame_camera()
print("Generated scene complete.")
