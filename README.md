
# Secure HR AI Assistant

## Overview

This project explores how AI agents can securely interact with
enterprise data using MCP, an LLM gateway, and role-based access
control (RBAC).

I built an AI assistant that allows users to retrieve employee
compensation information through natural-language queries while
respecting their access permissions.

The LLM understands user requests and selects the appropriate
tools, while a separate security layer controls what information
each user can access. This ensures that authorization does not
depend solely on the LLM's behavior.

## System Architecture

```text
                  User
                    |
                 AI Agent
                /        \
               /          \
      LiteLLM Gateway    MCP Server
             |                |
        GPT-4o-mini      Security Layer
                            (RBAC)
                          /    |    \
                         /     |     \
                   Employee   User   Audit
                     Data    Roles   Logs
```

The agent communicates with the LLM through LiteLLM and retrieves
employee information through the MCP server. The security layer
checks user permissions and filters restricted fields before
returning data to the agent.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| AI Model | GPT-4o-mini |
| LLM Gateway | LiteLLM |
| Tool Integration | MCP / FastMCP |
| API Client | OpenAI Python SDK |
| Access Control | RBAC, field-level filtering |
| Data Storage | JSON |
| Testing | pytest, pytest-asyncio |
| Communication | Async Python, MCP stdio |

## Security Testing

The project includes automated tests at three levels:

- **Unit testing:** Validates access control policies.
- **Integration testing:** Verifies MCP communication and permission enforcement.
- **End-to-end testing:** Evaluates the AI agent against prompt injection, privilege escalation, identity impersonation, and unauthorized data access.

## Dataset

Public employee remuneration data from the City of Vancouver
is used to simulate an enterprise HR environment.