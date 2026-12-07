using Microsoft.Web.WebView2.Core;
using Microsoft.Web.WebView2.WinForms;

namespace TartanSettMaker;

public sealed class MainForm : Form
{
    private readonly WebView2 _web = new() { Dock = DockStyle.Fill };

    public MainForm()
    {
        Text = "Tartan Sett Maker";
        ClientSize = new Size(1100, 760);
        MinimumSize = new Size(480, 400);
        BackColor = Color.FromArgb(0xE4, 0xE1, 0xDC);
        Controls.Add(_web);
        Load += OnLoad; // initialise on the UI thread, never in Task.Run
    }

    private async void OnLoad(object? sender, EventArgs e)
    {
        try
        {
            // The MSIX install folder is read-only, so WebView2 data goes to LocalAppData.
            string dataDir = Path.Combine(
                Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                "TartanSettMaker", "WebView2");
            Directory.CreateDirectory(dataDir);

            var env = await CoreWebView2Environment.CreateAsync(null, dataDir);
            await _web.EnsureCoreWebView2Async(env);

            string www = Path.Combine(AppContext.BaseDirectory, "www");
            _web.CoreWebView2.SetVirtualHostNameToFolderMapping(
                "tartan.app", www, CoreWebView2HostResourceAccessKind.Allow);
            _web.CoreWebView2.Settings.AreDevToolsEnabled = false;
            _web.CoreWebView2.Settings.IsStatusBarEnabled = false;
            _web.CoreWebView2.Navigate("https://tartan.app/index.html");
        }
        catch (WebView2RuntimeNotFoundException)
        {
            MessageBox.Show(this,
                "Tartan Sett Maker needs the Microsoft Edge WebView2 Runtime.\n" +
                "Install it from https://go.microsoft.com/fwlink/p/?LinkId=2124703 and start the app again.",
                "Tartan Sett Maker", MessageBoxButtons.OK, MessageBoxIcon.Information);
            Close();
        }
        catch (Exception ex)
        {
            MessageBox.Show(this, "Tartan Sett Maker could not start:\n\n" + ex.Message,
                "Tartan Sett Maker", MessageBoxButtons.OK, MessageBoxIcon.Error);
            Close();
        }
    }
}
