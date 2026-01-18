Lab – Build and Run the Hello Server
====================================

1. **Create project + venv**
   ```powershell
   cd C:\src\codex
   .\scripts\New-McpVenv.ps1 -Name hello-mcp-lab
   pip install mcp
   ```

2. **Copy lesson reference**
   ```powershell
   Copy-Item -Recurse -Force `
     .\mcp-self-learning-tutorial\lessons\02-hello-mcp\server `
     .\hello-mcp-lab
   ```

3. **Inspect the code**
   - Open `hello-mcp-lab\server\server.py`.
   - Note how the `@mcp.tool()` decorator defines the `hello` tool.

4. **Run the server manually**
   ```powershell
   cd .\hello-mcp-lab\server
   ..\.\.venv\Scripts\python.exe server.py
   ```
   - Expect to see a blinking cursor (server waiting for a client).
   - Press `Ctrl+C` to stop.

5. **Observe logs (optional)**
   - In another window, run the server and connect via Claude Desktop (Lesson 03).
   - Tail `%APPDATA%\Claude\logs\mcp-server-hello-mcp.log`.

Checkpoint
----------

You should understand every line in `server.py` and be able to explain what happens when `mcp.run()` executes.
