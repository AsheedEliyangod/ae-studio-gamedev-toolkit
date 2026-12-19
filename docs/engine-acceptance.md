# Engine acceptance tests

Status: not yet executed. Use disposable projects, never proprietary production assets.

## Blender
1. Save a fresh scene containing only a default cube.
2. Run the bundled mesh exporter using the documented procedure.
3. Verify the exported JSON contains one mesh with 12 triangles.
4. Run `ae-toolkit mesh` against the exported JSON and verify the total.

## Unity
1. Create a disposable Unity project and attach FrameTimeExporter to an empty object.
2. Enter Play mode and capture 3600 samples.
3. Verify the CSV header is frame_ms and every sample is finite and positive.
4. Run `ae-toolkit performance` and generate a comparison report using two equivalent captures.
5. Run `ae-toolkit health` against the project and inspect the HTML locally.

## Evidence
Record engine version, OS, toolkit commit, commands, observed results and limitations. Review reports for private paths before publishing. Do not treat synthetic fixtures as live engine evidence.
