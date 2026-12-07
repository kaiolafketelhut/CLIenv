namespace TartanSettMaker;

internal static class Program
{
    // WebView2 and WinForms both need an STA UI thread.
    // Main must stay synchronous: async Main runs as MTA and causes
    // RPC_E_CHANGED_MODE (0x80010106), the certification crash.
    [STAThread]
    static void Main()
    {
        ApplicationConfiguration.Initialize();
        Application.Run(new MainForm());
    }
}
