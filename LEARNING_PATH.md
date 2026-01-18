Suggested Learning Path
=======================

Audience: solution/enterprise architects who want a hands-on understanding of MCP before rolling it out inside their organization.

Estimated effort: 4 focused sessions (~60–90 minutes each). Adjust as needed.

Session plan
------------

1. **Session 1 – Foundations**
   - Read `lessons/01-environment-setup/README.md`
   - Complete the lab to create isolated Python environments and install the MCP SDK.
   - Outcome: ready-to-use workstation with a mental model of MCP’s contract.

2. **Session 2 – Hello World**
   - Study `lessons/02-hello-mcp/README.md`
   - Build and run the hello-world server from `lessons/02-hello-mcp/server`.
   - Outcome: comfort with FastMCP decorators, tool schemas, and log locations.

3. **Session 3 – Client Integration**
   - Follow `lessons/03-claude-desktop/lab.md` to wire the hello server into Claude Desktop.
   - Outcome: ability to diagnose MCP handshake problems (ENOENT, disconnects, missing tools).

4. **Session 4 – Data Analytics**
   - Dive into `lessons/04-csv-analytics` to create a CSV-backed analytics server.
   - Add prompts and grouped statistic tools, then exercise them via Claude.
   - Outcome: confidence designing production-ready MCP tools for structured data.

Progress tracker
----------------

| Lesson | Date Started | Date Finished | Notes |
|--------|--------------|---------------|-------|
| 01     |              |               |       |
| 02     |              |               |       |
| 03     |              |               |       |
| 04     |              |               |       |

Next steps after the core path
------------------------------

- Extend Lesson 04 to include role/level filters or multiple datasets.
- Package the servers for deployment (Docker, systemd, etc.) and connect them to other MCP clients (Cline, Continue).
- Share feedback/issues via GitHub Discussions once the repo is published.
