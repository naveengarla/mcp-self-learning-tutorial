Lesson 02 – Hello MCP Server
============================

Objective
---------

Build a minimal FastMCP server that exposes a single tool, and understand the lifecycle (initialization, tool registration, runtime loop).

Highlights
----------

- Use the `FastMCP` helper to declare tools with decorators.
- Keep business logic pure (plain Python functions).
- Observe `tools/list` traffic in the client logs.

Reference implementation
------------------------

This lesson ships with `server/server.py`, which mirrors the hello-world example you already tested manually. Feel free to copy it into your own folder or type it out for muscle memory.

What to watch for
-----------------

- Always guard server startup with `if __name__ == "__main__": mcp.run()`.
- Tool names must be unique per server.
- The server process should stay alive until the client disconnects; an immediate exit means a dependency error or syntax issue.
