# Tartan Sett Maker 1.0.1.0

Fixes certification report 12/07/2026:
- 10.1.2.10: launch crash RPC_E_CHANGED_MODE. New host uses a synchronous [STAThread] Main,
  initialises WebView2 in Form.Load on the UI thread, and keeps WebView2 data in LocalAppData.
- 10.5.1: privacy.html (also in package/www) for https://kaiolafketelhut.github.io/kaiolafketelhut/privacy.html

Layout: TartanHost.csproj, Program.cs, MainForm.cs = host source; package/ = AppxManifest.xml,
Assets/, www/ (exe is added by the workflow). Workflow file goes to the repo's .github/workflows/.
