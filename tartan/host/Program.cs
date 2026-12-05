using Microsoft.Web.WebView2.Core;
using Microsoft.Web.WebView2.WinForms;

ApplicationConfiguration.Initialize();
Application.Run(new MainForm());

class MainForm : Form
{
    readonly WebView2 wv = new() { Dock = DockStyle.Fill };

    public MainForm()
    {
        Text = "Tartan Sett Maker";
        Width = 1100;
        Height = 760;
        Controls.Add(wv);
        Load += async (_, _) =>
        {
            var data = Path.Combine(
                Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                "TartanSettMaker");
            var env = await CoreWebView2Environment.CreateAsync(null, data);
            await wv.EnsureCoreWebView2Async(env);
            var www = Path.Combine(AppContext.BaseDirectory, "www");
            wv.CoreWebView2.SetVirtualHostNameToFolderMapping(
                "tartan.local", www, CoreWebView2HostResourceAccessKind.Allow);
            wv.Source = new Uri("https://tartan.local/index.html");
        };
    }
}
