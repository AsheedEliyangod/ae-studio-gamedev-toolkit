"""Check release archive contents without extracting files."""
from pathlib import Path
import tarfile
import zipfile

dist = Path("dist")
sdists = list(dist.glob("*.tar.gz"))
wheels = list(dist.glob("*.whl"))
assert len(sdists) == len(wheels) == 1, "Expected one wheel and one sdist"
with tarfile.open(sdists[0], "r:gz") as archive:
    names = {"/".join(n.split("/")[1:]) for n in archive.getnames()}
required = {"LICENSE", "README.md", "SECURITY.md", "docs/engine-acceptance.md",
            "examples/frames.csv", "integrations/unity/FrameTimeExporter.cs",
            "integrations/blender/export_mesh_report.py"}
assert required <= names, f"Missing source files: {required - names}"
with zipfile.ZipFile(wheels[0]) as archive:
    names = set(archive.namelist())
required = {"ae_toolkit.py", "health_report.py", "html_report.py", "interception.py"}
assert required <= names, f"Missing wheel modules: {required - names}"
print("Required distribution contents verified")
