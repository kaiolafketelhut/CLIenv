# Implementation Plan: Raspberry Pi MSIX App & GitHub Actions Workflow

## Objective
Create the MSIX build script (`make_raspberry_pi_msix.py`), layout package, `AppxManifest.xml` (with DisplayName `'Raspberry Pi'`, Publisher `CN=88544420-228E-4D31-8839-1D4CADF99C43`, Store ID `9NZWGD297FZW`), file type associations for `.ximg` and `.bin` (`application/vnd.x-mosfetq-dos-image`), and GitHub Actions workflow (`raspberry-pi-msix.yml`).

## Key Files & Context
- **Layout Directory**: `raspberry_pi_layout_x64/` and `raspberry_pi_layout_x86/`
- **Manifest**: `AppxManifest.xml` with `uap:Extension` for `.ximg` / `.bin` and MIME type `application/vnd.x-mosfetq-dos-image`.
- **Executable**: `ERP.exe` launcher / handler.
- **Build Script**: `make_raspberry_pi_msix.py`
- **Workflow**: `.github/workflows/raspberry-pi-msix.yml`

## Implementation Steps
1. Create `make_raspberry_pi_msix.py` supporting `x64` and `x86` layout generation, asset generation, `ERP.exe` packaging, and file association manifest declarations.
2. Create `.github/workflows/raspberry-pi-msix.yml` to automate building and packing the Raspberry Pi MSIX package on CI runners.
3. Verify local script execution syntax and structure.
4. Stage, commit, and push changes upon user approval.

## Verification & Testing
- Run python syntax check on `make_raspberry_pi_msix.py`.
- Validate GitHub Actions YAML syntax.
