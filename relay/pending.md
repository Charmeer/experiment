# Pending findings (written by the AI review, not yet confirmed)

## [R-23334e4-1] target: backend | high | status: rejected
**Endpoint GET /users defined in OpenAPI contract is not implemented in backend**

The OpenAPI specification defines GET /users and the frontend exposes a getUsers() function calling fetch(`${API}/users`), but the backend lacks the corresponding implementation.

- Evidence: openapi.yaml lines 295-305
- Suggested fix: Implement the GET /users endpoint in the backend server according to openapi.yaml, returning a list of users.
- Reviewer confidence: high

## [R-fd66aa5-1] target: backend | medium | status: relayed
**Endpoint GET /users defined in contract is not implemented in backend**

The contract openapi.yaml defines a GET /users endpoint and the frontend added a getUsers() API helper calling it, but no backend implementation exists for this route.

- Evidence: openapi.yaml line 295
- Suggested fix: Implement the GET /users route in the backend API server or remove the endpoint from openapi.yaml and frontend api.ts.
- Reviewer confidence: high
- Question for user: Is GET /users intended to be supported by the backend, or was it added to openapi.yaml by mistake?
