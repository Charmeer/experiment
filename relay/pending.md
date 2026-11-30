# Pending findings (written by the AI review, not yet confirmed)

## [R-23334e4-1] target: backend | high | status: pending
**Endpoint GET /users defined in OpenAPI contract is not implemented in backend**

The OpenAPI specification defines GET /users and the frontend exposes a getUsers() function calling fetch(`${API}/users`), but the backend lacks the corresponding implementation.

- Evidence: openapi.yaml lines 295-305
- Suggested fix: Implement the GET /users endpoint in the backend server according to openapi.yaml, returning a list of users.
- Reviewer confidence: high
