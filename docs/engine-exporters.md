# Engine exporters

## Blender (experimental preview; acceptance deferred to v0.2.0)
Save a project, open the supplied `integrations/blender/export_mesh_report.py` in the Blender Text Editor and run it. It writes a JSON report beside the saved blend file (refuses to overwrite a previous report; rename or move the old report before repeating). It counts evaluated triangles per mesh object, including modifiers, not GPU draw calls or instances. Run `ae-toolkit mesh path/to/report.json`.

## Unity
Copy `integrations/unity/FrameTimeExporter.cs` into Assets and attach it to an empty GameObject. Enter Play mode. The component captures unscaled frame intervals and writes a uniquely named CSV under persistentDataPath when disabled or when its sample limit is reached. Run `ae-toolkit performance path/to/frames.csv`. Frame intervals are not GPU timings; writing occurs after sampling. Use a standalone player for representative measurements.

Unity passed a [live full capture](validation/unity-full-capture.md). Blender has not passed engine-side exporter acceptance and is not a supported stable integration in v0.1.0. Do not commit private project reports without reviewing their contents.
