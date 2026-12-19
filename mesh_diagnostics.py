"""Inspect exported mesh statistics; does not read native Blender files."""
import json
from pathlib import Path

def inspect_mesh_report(path, triangle_budget=50000):
    if triangle_budget < 1:
        raise ValueError("Triangle budget must be positive")
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("Expected a list of mesh records")
    total, warnings = 0, []
    for mesh in data:
        if not isinstance(mesh, dict):
            raise ValueError("Expected mesh object")
        name, triangles = mesh.get("name"), mesh.get("triangles")
        if not isinstance(name, str) or not name or type(triangles) is not int or triangles < 0:
            raise ValueError("Invalid mesh name or triangle count")
        total += triangles
        if triangles > triangle_budget:
            warnings.append({"name": name, "triangles": triangles})
    return {"mesh_count": len(data), "total_triangles": total, "over_budget": warnings}
