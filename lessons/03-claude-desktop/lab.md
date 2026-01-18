Lab – Wire Hello MCP into Claude Desktop
========================================

1. **Stop manual server runs**
   - Ensure no terminal is currently running `server.py`. Claude will launch it.

2. **Install/verify Claude Desktop**
   - Download latest build from Anthropic.
   - Sign in and complete onboarding.

3. **Edit MCP config**
   - Path: `%APPDATA%\Claude\claude_desktop_config.json`
   - Insert:
     ```json
     {
       "mcpServers": {
         "hello-mcp": {
           "command": "C:\\src\\codex\\hello-mcp-lab\\.venv\\Scripts\\python.exe",
           "args": ["C:\\src\\codex\\hello-mcp-lab\\server\\server.py"]
         }
       }
     }
     ```
   - Keep existing entries, just append if needed.

4. **Restart Claude Desktop**
   - Quit from system tray and reopen to pick up the new config.

5. **Validate connection**
   - Open Claude Desktop → MCP panel.
   - Confirm `hello-mcp` shows `running`.
   - Ask Claude: “Use the `hello` tool with name `Claude`.”

6. **Inspect logs**
   - Tail `%APPDATA%\Claude\logs\mcp-server-hello-mcp.log`.
   - Note the initialize call, tools list, and tool invocation.

Troubleshooting tips:
- `ENOENT` → path typo or venv missing.
- `ModuleNotFoundError: mcp` → install `pip install mcp` inside the venv specified in config.
- Server not listed → Claude not restarted or JSON invalid (use https://jsonlint.com).
