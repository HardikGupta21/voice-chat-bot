# Voice Chatbot using MCP and ACP/A2A

This project implements a **basic voice/chatbot system** demonstrating:
- Tool interoperability using **MCP (Model Context Protocol)**
- Agent-to-agent delegation using **ACP / A2A-style REST communication**

The system is intentionally kept simple and modular to clearly show protocol usage, separation of concerns, and dialog routing.

---

## High-Level Architecture

User Input (Text / Voice Stub)
→ ASR (stub)
→ Intent & Entity Extraction
→ Dialog Manager
→
• MCP Tool Server (JSON-RPC) for actions  
• ACP/A2A Specialist Agent for delegated reasoning

---

## Components

### 1. Host Application
Responsible for:
- Accepting user input
- ASR (stubbed for text input)
- Intent and entity extraction
- Dialog management
- Routing requests to:
  - MCP Tool Server (for actions)
  - ACP/A2A Agent (for specialist reasoning)

Runs on **port 7000**

---

### 2. MCP Tool Server
Implements a JSON-RPC 2.0 style API exposing tools:
- `tools/searchFlights`
- `tools/checkSeats`
- `tools/bookFlight`

Demonstrates **tool interoperability via MCP**.

Runs on **port 7001**

---

### 3. ACP/A2A Specialist Agent
Implements a REST-based agent that:
- Accepts delegated tasks from the host
- Provides seat recommendations based on user preference

Demonstrates **agent-to-agent communication (ACP/A2A style)**.

Runs on **port 7002**

---

### Steps to run:
1. create a virtual environment.
2. install all the dependencies from requirements.txt
3. Run three terminals:
    - T1: run mcp tools server
    - T2: run acp agent
    - T3: run host application
4. Use thunder client to test.