---
name: mcp-server-starter
description: Build a Model Context Protocol (MCP) server in TypeScript with zod input schemas, wrapping an existing HTTP API so AI agents can call high-level tools (create_user, list_events) instead of raw REST endpoints. Use when the user asks to create an MCP server, wrap an API as MCP tools, expose a service to AI agents via MCP, or register an MCP server in their agent config (opencode, Codex, Cursor). Covers tool registration, secrets handling, HTTP vs stdio transport, and config snippets.
---

# MCP Server Starter Skill

This skill is domain-neutral. Read the selected domain pack before defining
tools. Domain packs should determine which actions are safe, which data may be
agent-visible, and which mutations require confirmation.

Any tool that changes money, inventory, permissions, personal data, or
irreversible state must enforce authorization, validate input, use idempotency
where needed, require explicit confirmation when appropriate, and write an
audit event. Never expose secrets or restricted personal data in tool results.

Build a TypeScript MCP server that exposes an existing (or planned) HTTP API as
high-level tools. The value of MCP: the AI agent calls `create_account(...)` and
never needs to know endpoints, methods, bodies, content types, auth headers,
pagination, or rate limits — the MCP server hides all of that. Sensitive values
(API keys, service tokens) live inside the MCP server, not in the agent's
context.

## When to build one

- The project has (or will have) an HTTP API with more than a couple of
  endpoints the agent will need often.
- You want the agent to work with the service without pasting API docs into
  every session.
- You want secrets kept server-side.

If it's one or two trivial endpoints, using the API directly (with an
`API_DOC.md` the agent can read) is often enough — MCP pays off as the surface
grows.

## Steps

1. **API doc first** — if none exists, generate a brief `API_DOC.md` from the
   current implementation (endpoints, methods, bodies, auth, responses) so the
   MCP tools can be mapped accurately.
2. **Scaffold** — a small TypeScript project:
   ```
   npm init -y
   npm i @modelcontextprotocol/sdk zod express
   npm i -D typescript tsx @types/node @types/express
   ```
   (`express` only if using HTTP transport with an existing server; the SDK
   can also run standalone.)
3. **Define tools** — one tool per meaningful user/agent action, NOT one per
   REST endpoint. Good: `create_account`, `list_events`, `login`. Bad:
   `post_auth_register_v1`. Each tool gets:
   - `title` — short human label.
   - `description` — one sentence the agent reads to decide when to call it.
   - `inputSchema` — a zod raw shape, e.g.
     ```ts
     inputSchema: {
       name: z.string().min(1),
       email: z.string().email(),
       password: z.string().min(8),
       language: z.enum(["en", "my"]).optional(),
     }
     ```
4. **Implement handlers** — the handler calls your real API (via `fetch` to the
   base URL) or service layer, maps success to a text result, maps errors to a
   structured error result. Never throw raw stack traces back to the agent.
5. **Keep secrets here** — API keys, service tokens, JWT signing secrets that
   the MCP's backing API needs live in the MCP server's environment, read via
   `process.env`. The agent never sees them.
6. **Transport** —
   - **HTTP service** (book's example): run the MCP server behind an HTTP
     server, e.g. on `http://localhost:8787/mcp`. Good for a long-lived local
     service or a shared remote MCP.
   - **stdio** — spawned as a subprocess by the agent. Simpler for
     single-user local use.
   Pick based on how the user will run it; support both if unsure.
7. **Register in the agent** —
   - **opencode** (`opencode.json`):
     ```json
     {
       "mcp": {
         "workshop": {
           "type": "local",
           "command": ["npx", "tsx", "src/server.ts"],
           "enabled": true,
           "environment": { "API_BASE_URL": "http://localhost:3000" }
         }
       }
     }
     ```
     or for a running HTTP server: `"type": "remote", "url": "http://127.0.0.1:8787/mcp"`.
   - **Codex** (`config.toml`):
     ```toml
     [mcp_servers.workshop]
     url = "http://127.0.0.1:8787/mcp"
     enabled = true
     startup_timeout_sec = 10
     tool_timeout_sec = 60
     ```
   - **Cursor** — Settings → MCP → Add new MCP server, JSON similar to
     opencode's shape.
8. **Run and verify** — start the backing API, start the MCP server, then in a
   fresh agent session invoke a tool (e.g. "List current workshop events") and
   confirm it works end-to-end. Both the API and the MCP must be running.
9. **Document** — add a short section to the project README or `API_DOC.md`
   listing the MCP tools, how to run the server, and how it's registered in
   each supported agent.

## Reference: server code sketch

```ts
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const server = new McpServer({ name: "workshop", version: "1.0.0" });

server.registerTool(
  "create_account",
  {
    title: "Create attendee account",
    description: "Create an attendee account through the auth API.",
    inputSchema: {
      name: z.string().min(1),
      email: z.string().email(),
      password: z.string().min(8),
      language: z.enum(["en", "my"]).optional(),
    },
  },
  async ({ name, email, password, language }) => {
    try {
      const payload = await requestApi("/auth/register", {
        method: "POST",
        body: { name, email, password },
        language,
      });
      return { content: [{ type: "text", text: JSON.stringify(payload) }] };
    } catch (error) {
      return {
        content: [{ type: "text", text: `Error: ${String(error)}` }],
        isError: true,
      };
    }
  }
);

const transport = new StdioServerTransport();
await server.connect(transport);
```

(Adapt to the SDK version in use; check https://modelcontextprotocol.io for
current API before finalizing.)

## Existing useful MCPs

- **Context7** (https://github.com/upstash/context7) — up-to-date library
  documentation for the agent; install via the agent's MCP settings.
- **DigitalOcean MCP** — for deployment automation (apps, databases, docs);
  requires a DO Personal Access Token (see the `deployment` skill).
