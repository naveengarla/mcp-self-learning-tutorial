Exercises – Extend the Hello Server
===================================

1. **Add a second tool**
   - Implement `@mcp.tool()` called `echo` that returns the provided string.
   - Restart the server and confirm two tools show up in client logs.

2. **Handle parameters**
   - Modify the existing `hello` tool to accept `greeting` and `name`.
   - Default `greeting` to `"Hello"` and ensure missing values fall back to defaults.

3. **Document schema expectations**
   - Write a short note explaining how FastMCP infers the JSON schema from type hints.
   - Mention how optional parameters appear in the schema.

4. **Stretch:** add stderr logging
   - Use `print("Received request", file=sys.stderr)` inside a tool.
   - Confirm the message appears in the Claude MCP log.

Compare your work to the reference implementation only after attempting all tasks.
