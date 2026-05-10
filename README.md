# MCP Todo Agent Demo 🚀

A hands-on project demonstrating the evolution of AI agents from:

1. **Traditional Tool Calling (Non-MCP)**
2. **MCP STDIO Integration**
3. **MCP SSE Integration**

This project helps understand how modern AI agents interact with tools using the **Model Context Protocol (MCP)**.

---

# 📚 What This Project Demonstrates

This repository contains **3 different architectures** for building AI agents:

| Type | Communication | Tool Location |
|---|---|---|
| Non-MCP Agent | Direct Python Calls | Inside Agent |
| MCP STDIO Agent | stdin/stdout | External MCP Server |
| MCP SSE Agent | HTTP/SSE | Remote MCP Server |

---

# 🧠 Key Learning Concepts

- OpenAI Tool Calling
- AI Agent Architecture
- MCP (Model Context Protocol)
- STDIO Transport
- SSE Transport
- Tool Orchestration
- Distributed AI Systems
- Externalized Tool Servers

---

# 🏗️ Project Structure

```text
.
├── todo_agent_non_mcp.py
├── todo_agent_stdio.py
├── todo_agent_sse.py
├── todo_mcp_server_stdio.py
├── todo_mcp_server_sse.py
└── claude_desktop_config.json
```

---

# ⚙️ Requirements

Install dependencies:

```bash
pip install openai openai-agents fastmcp
```

Set your OpenAI API key:

## Windows (PowerShell)

```powershell
$env:OPENAI_API_KEY="your_api_key"
```

## Linux / Mac

```bash
export OPENAI_API_KEY="your_api_key"
```

---

# 1️⃣ Non-MCP Todo Agent

Traditional tool-calling architecture using OpenAI function calling directly inside the agent.

## Architecture

```text
User
  ↓
OpenAI Model
  ↓
Local Python Functions
```

## Run

```bash
python todo_agent_non_mcp.py
```

## Example

```text
You: add gym workout

🛠 TOOL: create_todo
📥 ARGS: {'task': 'gym workout'}

📤 RESULT:
{
  'success': True,
  'message': 'Added task: gym workout',
  'todos': ['gym workout']
}

Agent: I've added gym workout to your todo list.
```

---

# 2️⃣ MCP STDIO Version

Uses an external MCP server communicating via **stdin/stdout**.

## Architecture

```text
Agent
   ↓ STDIO
MCP Server
```

## Run

### Start Agent

```bash
python todo_agent_stdio.py
```

The agent automatically launches the MCP server process.

## Example

```text
You: add gym workout
Agent: ✅ Added: gym workout

You: show todos
Agent: ['gym workout']
```

---

# 3️⃣ MCP SSE Version

Uses a remote MCP server communicating via **HTTP + Server-Sent Events (SSE)**.

## Architecture

```text
Agent
   ↓ HTTP/SSE
Remote MCP Server
```

---

## Step 1 — Start SSE MCP Server

```bash
python todo_mcp_server_sse.py
```

Server runs on:

```text
http://127.0.0.1:8001/sse
```

---

## Step 2 — Start SSE Agent

```bash
python todo_agent_sse.py
```

---

## Example

```text
You: add gym workout
Agent: ✅ Added: gym workout

You: list todos
Agent: ['gym workout']

You: delete gym workout
Agent: 🗑️ Deleted: gym workout
```

---

# 🖥️ Claude Desktop MCP Integration

Example configuration:

```json
{
  "mcpServers": {
    "todo-server": {
      "command": "python",
      "args": [
        "C:\\Users\\rohit\\Desktop\\mcp_todo\\todo_mcp_server_stdio.py"
      ]
    }
  }
}
```

This allows Claude Desktop to:
- launch the MCP server
- discover tools automatically
- invoke tools dynamically during chat

---

# 🔍 Understanding The Difference

## Non-MCP

Tools are tightly coupled inside the agent.

```text
Agent → Local Functions
```

---

## MCP STDIO

Tools are externalized into a local MCP server.

```text
Agent → STDIO → MCP Server
```

---

## MCP SSE

Tools become remote services.

```text
Agent → HTTP/SSE → Remote MCP Server
```

---

# 🧠 Important Concept

MCP is **not** the AI model.

The intelligence still comes from:
- OpenAI GPT models
- Claude
- Gemini
- other LLMs

MCP only standardizes:
- tool discovery
- tool execution
- communication between agents and tools

---

# 🚀 Future Improvements

Possible extensions:

- Persistent storage (SQLite/Postgres)
- Multi-user support
- Authentication
- Streaming responses
- RAG integration
- Knowledge Graph tools
- Vector DB tools
- Multi-agent orchestration

---

# 📖 Learning Outcome

This project demonstrates the evolution from:

```text
Traditional Tool Calling
        ↓
AI Agents
        ↓
MCP STDIO
        ↓
MCP SSE
        ↓
Distributed AI Systems
```

---

# 🛠️ Technologies Used

- OpenAI API
- OpenAI Agents SDK
- FastMCP
- Python
- MCP (Model Context Protocol)

---

# 📌 References

- https://openai.github.io/openai-agents-python/
- https://gofastmcp.com/
- https://modelcontextprotocol.io/
