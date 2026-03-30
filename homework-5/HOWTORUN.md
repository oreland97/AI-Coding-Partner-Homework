# ▶️ How to Run — Homework 5 MCP Servers

---

## 1. Prerequisites

| Requirement | Version |
|-------------|---------|
| Node.js | ≥ 18 |
| Python | ≥ 3.10 |
| npm / npx | bundled with Node.js |
| uv / uvx | ≥ 0.4 (install: `curl -LsSf https://astral.sh/uv/install.sh \| sh`) |

---

## 2. Task 4 — Custom FastMCP Server

### 2.1 Install Python dependencies

```bash
cd homework-5/custom-mcp-server
python3.13 -m venv .venv          # requires Python ≥ 3.10
source .venv/bin/activate
pip install -r requirements.txt
```

### 2.2 List all tools and resources

```bash
cd homework-5/custom-mcp-server
source .venv/bin/activate

fastmcp list --server-spec server.py --resources
```

Expected output:
```
Tools (1)
  read(word_count: int = 30) -> dict
    Read content from lorem-ipsum.md and return the requested number of words.
    ...
```

### 2.3 Call the `read` tool ← **screenshot this**

```bash
# Default (30 words)
fastmcp call --server-spec server.py --target read

# Custom word count
fastmcp call --server-spec server.py --target read word_count=50
```

Expected output:
```json
{
  "result": "Lorem Ipsum Lorem ipsum dolor sit amet, consectetur adipiscing elit. ..."
}
```

### 2.4 Read the resource URI directly ← **screenshot this**

```bash
fastmcp call --server-spec server.py --target "lorem-ipsum://text/30"

# More words
fastmcp call --server-spec server.py --target "lorem-ipsum://text/100"
```

> ⚠️ The venv must be **activated** (`source .venv/bin/activate`) before running these commands so `fastmcp` is on your PATH.

---

## 3. Connect MCP Configuration

The `.mcp.json` file in this folder configures all four servers. Depending on your AI client:

### GitHub Copilot (VS Code)

Place or symlink `.mcp.json` at your **workspace root** or add it to `.vscode/settings.json`.  
VS Code picks up `.mcp.json` automatically in the workspace root.

### Claude Desktop (macOS)

Copy the server entries into:

```
~/Library/Application Support/Claude/claude_desktop_config.json
```

Merge the `mcpServers` block from `.mcp.json` into that file.

---

## 4. Set Required Environment Variables

Before launching your AI client, export the following in your shell or add to `~/.zshrc`:

```bash
# GitHub MCP
export GITHUB_PERSONAL_ACCESS_TOKEN="ghp_your_token_here"

# Jira MCP
export JIRA_URL="https://your-org.atlassian.net"
export JIRA_USERNAME="your@email.com"
export JIRA_API_TOKEN="your_jira_api_token"
```

> ⚠️ Never commit real tokens. Use environment variables only.

---

## 5. Task 1 — GitHub MCP

The server is registered in `.mcp.json` under `"github"` and uses the official package:

```
@modelcontextprotocol/server-github
```

No manual installation needed — `npx` downloads it on first run.

**Example prompt to test:**
> "List the last 5 pull requests on my repository `<owner>/<repo>`."

---

## 6. Task 2 — Filesystem MCP

The server is registered in `.mcp.json` under `"filesystem"` and uses:

```
@modelcontextprotocol/server-filesystem
```

The configured root path is the `AI-Coding-Partner-Homework` directory.  
Edit the path in `.mcp.json` if you need a different directory.

**Example prompt to test:**
> "List all files in the homework-5 directory."

---

## 7. Task 3 — Jira MCP

The server is registered in `.mcp.json` under `"jira"` and uses:

```
mcp-atlassian   (installed via uvx)
```

Install uv if not present:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Example prompt to test:**
> "Give me the Jira tickets of the last 5 bugs on project `<PROJECT_KEY>`."

---

## 8. Usage — `read` Tool in Custom Server

Once the AI client is connected to the `custom-lorem-ipsum` MCP server, you can call:

| Prompt | Result |
|--------|--------|
| `Use the read tool with word_count 30` | Returns first 30 words of lorem-ipsum.md |
| `Use the read tool with word_count 100` | Returns first 100 words |
| `Read the lorem-ipsum resource for 50 words` | Client reads `lorem-ipsum://text/50` |

