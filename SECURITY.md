
# Security Policy

## 1. Input Validation

All tool arguments must be validated
using Pydantic before execution.

## 2. Tool Permissions

The system supports three permission levels:

- PUBLIC
- AUTHENTICATED
- ADMIN

Users cannot execute tools requiring
higher permission levels.

## 3. Confirmation

Sensitive tools must require explicit
user confirmation before execution.

Example:

delete_website

## 4. Execution Limits

The agent must enforce:

- Maximum tool calls
- Tool execution timeouts
- Maximum parallel workers

## 5. API Key Protection

API keys must be stored in environment
variables.

Never commit .env files to GitHub.

## 6. Error Handling

Invalid arguments, unknown tools,
permission failures and execution errors
must be handled safely.

## 7. Tool Safety

LLM-generated tool requests are untrusted.

Every tool request must pass through
validation and permission checks.

## 8. Parallel Execution

Only independent and authorized tools
should execute concurrently.

## 9. Sensitive Operations

Destructive operations must not execute
without explicit confirmation.

## 10. Production Considerations

- Use authenticated identities.
- Apply least-privilege permissions.
- Isolate untrusted tool execution.
- Maintain audit logs.
- Protect sensitive conversation data.
- Never trust LLM-generated permissions.
