"""Run inside Blender's Python environment to export evaluated mesh statistics."""
import bpy
import json
from pathlib import Path

def export_report(path):
    depsgraph = bpy.context.evaluated_depsgraph_get()
    records = []
    for obj in bpy.context.scene.objects:
        if obj.type != "MESH":
            continue
        evaluated = obj.evaluated_get(depsgraph)
        mesh = evaluated.to_mesh()
        try:
            mesh.calc_loop_triangles()
            records.append({"name": obj.name, "triangles": len(mesh.loop_triangles)})
        finally:
            evaluated.to_mesh_clear()
    with Path(path).open("x", encoding="utf-8") as output:
        json.dump(records, output, indent=2)

if __name__ == "__main__":
    if not bpy.data.filepath:
        raise RuntimeError("Save the Blender project first")
    export_report(Path(bpy.data.filepath).with_suffix(".mesh-report.json"))
