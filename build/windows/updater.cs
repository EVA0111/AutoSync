// AutoSync updater.exe: the small window that installs an update. Based on EVA toolkit's updater.
// AutoSync starts it and closes. It waits for AutoSync to end, downloads the release ZIP, checks its SHA-256,
// unpacks it, swaps the files into the app folder and starts AutoSync again. Files it does not replace (reports,
// optional AI packages) stay. Replaced files are kept until the end and put back if anything fails.
//   "AutoSync updater.exe" --pid N --dir "<app folder>" --url URL --size BYTES --sha256 HEX --version v1.4.5 [--nostart 1]
// Compiled by build-portable.ps1 with the C# 5 compiler that comes with Windows.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.IO.Compression;
using System.Net;
using System.Security.Cryptography;
using System.Threading;
using System.Windows.Forms;

[assembly: System.Reflection.AssemblyTitle("AutoSync updater")]
[assembly: System.Reflection.AssemblyProduct("AutoSync")]

class CancelledException : Exception { }

class UpdaterForm : Form
{
    const string AppExe = "AutoSync.exe";
    static readonly char Sep = Path.DirectorySeparatorChar;
    string pid = "", dir = "", url = "", sha = "", version = "";
    long size;
    bool noStart;                                              // --nostart 1: for tests, nothing is started and the window closes
    volatile bool cancel, canCancel = true;
    double frac;
    bool marquee, failed, done;
    int tick;
    Label title, status, pct;
    Panel bar;
    Button button;
    System.Windows.Forms.Timer anim;
    string up, log;
    public int Code = 1;

    static Color Bg = Color.FromArgb(17, 21, 29), Fg = Color.FromArgb(230, 236, 245), Dim = Color.FromArgb(140, 152, 170),
                 Accent = Color.FromArgb(70, 185, 168), Track = Color.FromArgb(36, 46, 60);

    public UpdaterForm(string[] a)
    {
        for (int i = 0; i + 1 < a.Length; i += 2)
        {
            switch (a[i])
            {
                case "--pid": pid = a[i + 1]; break;
                case "--dir": dir = Path.GetFullPath(a[i + 1]); break;
                case "--url": url = a[i + 1]; break;
                case "--size": long.TryParse(a[i + 1], out size); break;
                case "--sha256": sha = a[i + 1].ToLowerInvariant(); break;
                case "--version": version = a[i + 1]; break;
                case "--nostart": noStart = true; break;
            }
        }
        up = Path.Combine(dir, "update");
        log = Path.Combine(up, "updater.log");

        Text = "AutoSync update";
        ClientSize = new Size(480, 190);
        FormBorderStyle = FormBorderStyle.FixedDialog;
        MaximizeBox = false;
        StartPosition = FormStartPosition.CenterScreen;
        BackColor = Bg; ForeColor = Fg;
        Font = new Font("Segoe UI", 9.5f);
        title = new Label { Left = 22, Top = 18, Width = 436, Height = 26, Font = new Font("Segoe UI", 13f, FontStyle.Bold), Text = ("Updating AutoSync to " + version).Trim() };
        status = new Label { Left = 22, Top = 54, Width = 436, Height = 22, ForeColor = Dim, Text = "Starting…" };
        bar = new Panel { Left = 22, Top = 86, Width = 436, Height = 12, BackColor = Track };
        bar.Paint += PaintBar;
        pct = new Label { Left = 22, Top = 106, Width = 436, Height = 20, ForeColor = Dim, Text = "" };
        button = new Button { Left = 358, Top = 142, Width = 100, Height = 30, Text = "Cancel", FlatStyle = FlatStyle.Flat, BackColor = Track, ForeColor = Fg };
        button.Click += delegate { OnButton(); };
        Controls.AddRange(new Control[] { title, status, bar, pct, button });
        anim = new System.Windows.Forms.Timer { Interval = 40 };
        anim.Tick += delegate { tick++; if (marquee) bar.Invalidate(); };
        anim.Start();
        Shown += delegate { new Thread(Run) { IsBackground = true }.Start(); };
        FormClosing += delegate (object s, FormClosingEventArgs e)
        {
            if (done || failed) return;
            e.Cancel = true;                                   // the worker closes the window once it has stopped safely
            if (canCancel) OnButton();
        };
    }

    void PaintBar(object s, PaintEventArgs e)
    {
        var g = e.Graphics; g.Clear(Track);
        using (var b = new SolidBrush(Accent))
        {
            if (marquee) { int w = 120, x = (tick * 6) % (bar.Width + w) - w; g.FillRectangle(b, x, 0, w, bar.Height); }
            else g.FillRectangle(b, 0, 0, (int)(bar.Width * Math.Max(0, Math.Min(1, frac))), bar.Height);
        }
    }

    void Ui(Action a) { try { if (IsHandleCreated) BeginInvoke(a); } catch { } }
    void Set(string text, double f, bool mq, string right)
    {
        Ui(delegate { status.Text = text; frac = f; marquee = mq; pct.Text = right ?? ""; bar.Invalidate(); });
    }
    void Log(string line) { try { Directory.CreateDirectory(up); File.AppendAllText(log, DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss ") + line + "\r\n"); } catch { } }
    static string Mb(long n) { return (n / 1048576.0).ToString(n > 10485760 ? "0" : "0.0") + " MB"; }

    void OnButton()
    {
        if (failed || done) { StartApp(); Close(); return; }
        if (canCancel) { cancel = true; button.Enabled = false; status.Text = "Cancelling…"; }
    }

    void StartApp()
    {
        if (noStart) return;
        try { Process.Start(new ProcessStartInfo(Path.Combine(dir, AppExe)) { WorkingDirectory = dir, UseShellExecute = false }); }
        catch (Exception e) { Log("start failed: " + e.Message); }
    }

    void Check() { if (cancel) throw new CancelledException(); }

    static void Retry(Action a)                                // files that the closing app or an antivirus scan still holds
    {
        for (int i = 0; ; i++)
        {
            try { a(); return; }
            catch (IOException) { if (i >= 15) throw; }
            catch (UnauthorizedAccessException) { if (i >= 15) throw; }
            Thread.Sleep(1000);
        }
    }

    static void Remove(string folder) { try { if (Directory.Exists(folder)) Directory.Delete(folder, true); } catch { } }

    void WaitForApp()
    {
        Set("Waiting for AutoSync to close…", 0, true, "");
        int n; if (!int.TryParse(pid, out n) || n <= 0) return;
        try { using (var p = Process.GetProcessById(n)) { for (int i = 0; i < 120 && !p.HasExited; i++) { Check(); Thread.Sleep(500); } } }
        catch (ArgumentException) { }                          // already closed
    }

    void Download(string zip)
    {
        ServicePointManager.SecurityProtocol = (SecurityProtocolType)3072;   // TLS 1.2
        var req = (HttpWebRequest)WebRequest.Create(url);
        req.UserAgent = "AutoSync-updater"; req.Timeout = 30000; req.ReadWriteTimeout = 30000;
        string got;
        using (var hash = SHA256.Create())
        using (var res = (HttpWebResponse)req.GetResponse())
        using (var input = res.GetResponseStream())
        using (var output = File.Create(zip))
        {
            long total = res.ContentLength > 0 ? res.ContentLength : size, sum = 0, last = 0; var buf = new byte[1 << 16]; int r;
            var sw = Stopwatch.StartNew();
            while ((r = input.Read(buf, 0, buf.Length)) > 0)
            {
                Check(); output.Write(buf, 0, r); hash.TransformBlock(buf, 0, r, null, 0); sum += r;
                if (sw.ElapsedMilliseconds - last < 80) continue;
                last = sw.ElapsedMilliseconds;
                double f = total > 0 ? (double)sum / total : 0;
                Set("Downloading…", .7 * f, false, Mb(sum) + (total > 0 ? " of " + Mb(total) + " (" + (int)(100 * f) + "%)" : ""));
            }
            hash.TransformFinalBlock(buf, 0, 0);
            got = BitConverter.ToString(hash.Hash).Replace("-", "").ToLowerInvariant();
        }
        if (got != sha) throw new Exception("The download is damaged or is not the published file. Try again.");
    }

    // The ZIP holds one folder (AutoSync-v…-Windows-Portable). Its name is left out, to keep paths short.
    void Unpack(string zip, string staged)
    {
        Directory.CreateDirectory(staged);
        string inside = Path.GetFullPath(staged) + Sep;
        using (var z = ZipFile.OpenRead(zip))
        {
            int count = z.Entries.Count, i = 0;
            foreach (var en in z.Entries)
            {
                Check(); i++;
                string name = en.FullName.Replace('\\', '/');   // PowerShell writes ZIPs with backslashes
                int cut = name.IndexOf('/');
                if (cut < 0 || cut == name.Length - 1) continue;
                string target = Path.GetFullPath(Path.Combine(staged, name.Substring(cut + 1).Replace('/', Sep)));
                if (!target.StartsWith(inside, StringComparison.OrdinalIgnoreCase)) throw new Exception("The downloaded ZIP is not valid.");
                if (name.EndsWith("/")) { Directory.CreateDirectory(target); continue; }
                Directory.CreateDirectory(Path.GetDirectoryName(target)); en.ExtractToFile(target, true);
                if (i % 20 == 0 || i == count) Set("Unpacking…", .7 + .2 * i / count, false, i + " of " + count + " files");
            }
        }
        foreach (string need in new[] { AppExe, "resources/app.asar", "resources/engine/autosync.py", "resources/python/python.exe" })
            if (!File.Exists(Path.Combine(staged, need.Replace('/', Sep)))) throw new Exception("The downloaded ZIP does not contain AutoSync.");
    }

    // Moves inside one drive, so this takes seconds. This program's own file can be moved while it runs.
    void Install(string staged, string old)
    {
        var steps = new List<string[]>();                      // { installed file, its saved previous version or null }
        try
        {
            string[] files = Directory.GetFiles(staged, "*", SearchOption.AllDirectories);
            for (int i = 0; i < files.Length; i++)
            {
                string rel = files[i].Substring(staged.Length).TrimStart(Sep), dest = Path.Combine(dir, rel), saved = null, from = files[i];
                Directory.CreateDirectory(Path.GetDirectoryName(dest));
                if (File.Exists(dest))
                {
                    string keep = Path.Combine(old, rel);
                    Directory.CreateDirectory(Path.GetDirectoryName(keep));
                    Retry(delegate { File.Move(dest, keep); });
                    saved = keep;
                }
                steps.Add(new[] { dest, saved });
                Retry(delegate { File.Move(from, dest); });
                if (i % 10 == 0 || i == files.Length - 1) Set("Installing…", .9 + .1 * (i + 1) / files.Length, false, (i + 1) + " of " + files.Length + " files");
            }
        }
        catch (Exception e)
        {
            Log("install failed, restoring: " + e.Message);
            Set("Restoring the old version…", 0, true, "");
            bool whole = true;
            for (int i = steps.Count - 1; i >= 0; i--)
            {
                string dest = steps[i][0], saved = steps[i][1];
                try { Retry(delegate { if (File.Exists(dest)) File.Delete(dest); if (saved != null) File.Move(saved, dest); }); }
                catch (Exception x) { whole = false; Log("could not restore " + dest + ": " + x.Message); }
            }
            throw new Exception(whole ? "The old version was restored. " + e.Message
                : "Some files could not be restored. Download AutoSync again from GitHub. " + e.Message);
        }
    }

    void Run()
    {
        string zip = Path.Combine(up, "update.zip"), staged = Path.Combine(up, "new"), old = Path.Combine(up, "old");
        try
        {
            Log("update to " + version + " from " + url);
            if (sha.Length != 64) throw new Exception("The update has no checksum.");
            if (!File.Exists(Path.Combine(dir, AppExe))) throw new Exception("AutoSync is not in this folder.");
            WaitForApp();
            Remove(staged); Remove(old);
            Download(zip);
            Unpack(zip, staged);
            Check();
            canCancel = false; Ui(delegate { button.Enabled = false; });
            Install(staged, old);
            Log("done");
            File.WriteAllText(Path.Combine(up, "done"), version);   // AutoSync removes what is left at its next start
            Code = 0;
            Set("Done. Starting AutoSync…", 1, false, "");
            Finish(zip, staged);
        }
        catch (CancelledException)
        {
            Log("cancelled");
            Set("Cancelled. Starting AutoSync…", 0, false, "");
            Code = 2;
            Finish(zip, staged);
        }
        catch (Exception e)
        {
            Log("failed: " + e);
            try { File.Delete(zip); } catch { }
            Remove(staged);
            failed = true;
            if (noStart) { Ui(delegate { Close(); }); return; }
            Ui(delegate
            {
                ClientSize = new Size(480, 236);
                title.Text = "The update was not installed";
                status.ForeColor = Color.FromArgb(255, 140, 130); status.Height = 76; status.Text = e.Message;
                bar.Visible = false; marquee = false;
                pct.Top = 136; pct.Height = 40; pct.Text = "Details: " + log;
                button.Top = 190; button.Width = 130; button.Left = 328; button.Text = "Start AutoSync"; button.Enabled = true;
            });
        }
    }

    void Finish(string zip, string staged)
    {
        try { File.Delete(zip); } catch { }
        Remove(staged);
        done = true;
        StartApp();
        Thread.Sleep(900);
        Ui(delegate { Close(); });
    }
}

static class Program
{
    [STAThread]
    static int Main(string[] args)
    {
        Application.EnableVisualStyles();
        Application.SetCompatibleTextRenderingDefault(false);
        var form = new UpdaterForm(args);
        Application.Run(form);
        return form.Code;
    }
}
