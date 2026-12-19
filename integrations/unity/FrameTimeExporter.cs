using System;
using System.Globalization;
using System.IO;
using UnityEngine;

public sealed class FrameTimeExporter : MonoBehaviour
{
    [SerializeField, Min(1)] private int sampleCount = 3600;
    private float[] samples;
    private int count;

    private void OnEnable()
    {
        samples = new float[Mathf.Clamp(sampleCount, 1, 1000000)];
        count = 0;
    }

    private void Update()
    {
        if (count >= samples.Length) return;
        float ms = Time.unscaledDeltaTime * 1000f;
        if (ms > 0f && !float.IsNaN(ms) && !float.IsInfinity(ms))
            samples[count++] = ms;
        if (count == samples.Length) enabled = false;
    }

    private void OnDisable()
    {
        if (samples == null || count == 0) return;
        string path = Path.Combine(Application.persistentDataPath,
            "frames-" + Guid.NewGuid().ToString("N") + ".csv");
        try
        {
            using (var writer = new StreamWriter(path))
            {
                writer.WriteLine("frame_ms");
                for (int i = 0; i < count; i++)
                    writer.WriteLine(samples[i].ToString("R", CultureInfo.InvariantCulture));
            }
            Debug.Log("Frame report: " + path);
        }
        catch (IOException e) { Debug.LogError(e.Message); }
        finally { count = 0; }
    }
}
