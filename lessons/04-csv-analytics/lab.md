Lab – Build the Employee CSV MCP Server
=======================================

1. **Create project + venv**
   ```powershell
   cd C:\src\codex
   .\scripts\New-McpVenv.ps1 -Name employee-csv-lab
   pip install mcp
   ```

2. **Copy lesson server assets**
   ```powershell
   Copy-Item -Recurse -Force `
     .\mcp-self-learning-tutorial\lessons\04-csv-analytics\server `
     .\employee-csv-lab
   ```

3. **Review the dataset**
   - Open `employee-csv-lab\server\data\employees.csv`.
   - Note columns: id, name, country, role, skill, level.

4. **Inspect `server.py`**
   - Understand helper functions `_load_rows` and `_filter_rows`.
   - Observe how grouped counts are built with dictionaries.
   - Review `@mcp.prompt` usage for reusable templates.

5. **Run the server manually for sanity check**
   ```powershell
   cd .\employee-csv-lab\server
   ..\.\.venv\Scripts\python.exe server.py
   ```

6. **Add to Claude config**
   ```json
   "employee-csv": {
     "command": "C:\\src\\codex\\employee-csv-lab\\.venv\\Scripts\\python.exe",
     "args": ["C:\\src\\codex\\employee-csv-lab\\server\\server.py"]
   }
   ```

7. **Test via Claude Desktop**
   - Ask: “Use `count_employees` with country `India` and skill `.NET`.”
   - Ask: “Use `count_by_country`.”
   - Trigger prompt: “Run the `country_summary` prompt.”

Success criteria
----------------

- Both `hello-mcp` and `employee-csv` appear under Local MCP servers.
- Tool responses match expectations from the CSV data.
- Prompts execute without additional instructions.
