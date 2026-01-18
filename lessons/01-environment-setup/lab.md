Lab – Prepare Your MCP Workspace
================================

1. **Create project root**
   ```powershell
   New-Item -ItemType Directory -Path C:\src\codex -Force | Out-Null
   Set-Location C:\src\codex
   ```

2. **Install/verify Python**
   ```powershell
   python --version
   pip --version
   ```
   Ensure the version is 3.10 or newer. Install from python.org if needed.

3. **Bootstrap a reusable venv script**
   Save as `C:\src\codex\scripts\New-McpVenv.ps1`:
   ```powershell
   param(
     [Parameter(Mandatory)]
     [string]$Name
   )

   $root = Join-Path (Get-Location) $Name
   if (-not (Test-Path $root)) { New-Item -ItemType Directory -Path $root | Out-Null }

   $venvPath = Join-Path $root ".venv"
   if (-not (Test-Path $venvPath)) {
     Write-Host "Creating virtual environment in $venvPath"
     python -m venv $venvPath
   }
   & "$venvPath\Scripts\Activate.ps1"
   python -m pip install --upgrade pip
   ```

4. **Create your first empty project**
   ```powershell
   .\scripts\New-McpVenv.ps1 -Name mcp-scratch
   pip install mcp
   ```

5. **Capture references**
   - Bookmark https://modelcontextprotocol.io/docs for spec updates.
   - Pin Claude Desktop MCP log folder: `%APPDATA%\Claude\logs`.

**Expected result:** you can activate `C:\src\codex\mcp-scratch\.venv`, run `python -c "import mcp; print(mcp.__version__)"`, and know exactly where logs will appear once clients connect.
