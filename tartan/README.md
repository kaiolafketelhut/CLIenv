# Tartan Sett Maker (MSIX)
1. Create a GitHub repo, upload everything in this folder to the repo root, and push to main.
2. Actions tab > Build MSIX > Run workflow (it also runs on every push).
3. Download the TartanSettMaker-msix artifact and upload TartanSettMaker.msix under Packages in Partner Center.
Identity (already set in AppxManifest.xml): KaiOlafKetelhut.Tartansettmaker, CN=88544420-228E-4D31-8839-1D4CADF99C43.
The Store signs the package, so no certificate is needed.
