Exercises – Validate Your Setup
================================

1. **Document your environment**
   - Capture `python --version` and `pip list | Select-String mcp`.
   - Note which shell you will use for labs (PowerShell, cmd, etc.).

2. **Create a throwaway server folder**
   - Use `scripts\New-McpVenv.ps1 -Name demo-one`.
   - Inside that folder, create `server.py` with `print("Hello MCP")`.
   - Run it via the venv Python to confirm activation works.

3. **Locate Claude logs**
   - Navigate to `%APPDATA%\Claude\logs`.
   - Note the timestamp of the newest `mcp-server-*.log`.
   - This is where you will inspect issues later.

4. **Write a one-paragraph summary**
   - Explain MCP in your own words (who talks to whom, why isolation matters).
   - Drop the summary into your notes or share it with your team.

Only move to Lesson 02 once you can recreate the venv + activation steps without looking at the lab.
