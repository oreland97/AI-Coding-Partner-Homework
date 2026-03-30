# 🔌 Homework 5: Configure MCP Servers

> **Student Name**: [Your Name]
> **Date Submitted**: [Date]
> **AI Tools Used**: GitHub Copilot, Claude

---

## 📋 Project Overview

This homework demonstrates the configuration of **four MCP (Model Context Protocol) servers** with an AI development environment:

| # | Server | Description |
|---|--------|-------------|
| 1 | **GitHub MCP** | Connects the AI client to GitHub to list PRs, commits, and issues |
| 2 | **Filesystem MCP** | Gives the AI client read access to a local project directory |
| 3 | **Jira MCP** | Allows querying Jira tickets and projects directly from the AI client |
| 4 | **Custom FastMCP** | A custom Python MCP server exposing lorem-ipsum text via a resource and a tool |

---

## 🧩 Resources vs. Tools in MCP

### Resources
Resources are **URIs** that an AI client can **read from** — similar to files or API endpoints.  
They are passive: the client fetches content from them on demand.

**Example in this project:**
```
lorem-ipsum://text/50   →  returns the first 50 words of lorem-ipsum.md
```

### Tools
Tools are **callable actions** that the AI client can **invoke** to perform an operation and get a result back.  
They are active: the client sends a request and the server executes logic.

**Example in this project:**
```
read(word_count=50)   →  executes Python logic, reads lorem-ipsum.md, returns 50 words
```

---

## 📁 Project Structure

```
homework-5/
├── README.md                          ← this file
├── HOWTORUN.md                        ← setup and usage instructions
├── TASKS.md                           ← original task specification
├── .mcp.json                          ← MCP server configuration
├── custom-mcp-server/
│   ├── server.py                      ← FastMCP server implementation
│   ├── lorem-ipsum.md                 ← source text for the resource
│   └── requirements.txt               ← Python dependencies (fastmcp)
└── docs/
    └── screenshots/
        ├── github-mcp-result.png
        ├── filesystem-mcp-result.png
        ├── jira-mcp-result.png
        └── custom-mcp-read-tool-result.png
```

---

<div align="center">

*This project was completed as part of the AI-Assisted Development course.*

</div>

