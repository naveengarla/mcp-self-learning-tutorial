Exercises – Build Your Troubleshooting Playbook
===============================================

1. **Intentional failure**
   - Temporarily change the MCP config `command` to an invalid path.
   - Restart Claude, observe the error in `mcp-server-hello-mcp.log`.
   - Revert the path.

2. **Multiple servers**
   - Add a second entry pointing to the Lesson 04 CSV server (once complete).
   - Confirm both show up simultaneously in Claude.

3. **Log analysis**
   - Write down the sequence of JSON-RPC messages you see during startup.
   - Identify which line indicates the tool schema was accepted.

4. **User-facing instructions**
   - Draft a 5-step guide you could share with teammates for connecting their own MCP servers to Claude.

These exercises ensure you can act as first-line support when others hit MCP client configuration issues.
