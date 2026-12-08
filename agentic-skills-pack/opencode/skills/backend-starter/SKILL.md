---
name: backend-starter
description: Scaffold a new domain-neutral backend API on TypeScript + Express + Prisma (SQLite for local, PostgreSQL for production) with validation, testing, auth, API versioning, and safe error handling. Extend it with the selected project's domain pack. Use when the user asks to start a new backend/API project, scaffold an Express server, or build a REST API with this stack. This is a build specification to follow step by step, not pre-built code — generate the actual project files yourself.
---

# Backend Starter Skill

This skill is domain-neutral. Read the selected domain pack and the global
guardrails before adding business entities or workflows. Do not put a domain's
tables, states, or terminology into this starter by default.

Scaffold a production-ready backend API. Do not ship pre-generated code from
this skill — read the steps, then generate fresh files for the specific project
in front of you, adapting names and details to the user's request.

## Stack (author's recommended defaults — confirm with user if they hint at alternatives)

- Language: TypeScript
- Framework: Express
- ORM: Prisma
- Local/dev database: SQLite
- Production database: PostgreSQL
- Validation: Express Validator (or zod + express middleware if the user prefers)
- Middleware: CORS
- Test framework: Jest + Supertest
- Lint: ESLint + typescript-eslint
- Dev runner: `tsx` watch mode
- Auth: JWT
- Extras: API versioning (`/api/v1/...`), English/Myanmar language handling

If the user asks for Fastify, NestJS, Hono, Drizzle, or a different library,
follow their request instead — this stack is a default, not a mandate.

## Steps

1. **Confirm scope** — ask (or infer) the project name, database choice for
   local vs prod, whether they want auth and API versioning, and package
   manager.
2. **Init** — `npm init -y`, then install:
   ```
   npm i express cors express-validator jsonwebtoken bcryptjs @prisma/client
   npm i -D typescript tsx @types/express @types/cors @types/jsonwebtoken @types/bcryptjs @types/node jest ts-jest @types/jest supertest @types/supertest eslint @typescript-eslint/parser @typescript-eslint/eslint-plugin prisma
   ```
3. **TypeScript config** — `tsconfig.json` with `strict: true`, `module:
   NodeNext` (or `ESNext` + bundler resolution matching your runtime), `outDir:
   dist`, `rootDir: src`.
4. **Project structure** (the book's recommended separation):
   ```
   src/
     routes/       # Express routers, one file per resource, mounted under /api/v1
     controllers/  # Request → service orchestration, status codes
     services/     # Business logic, no Express types leaking in
     middleware/   # auth (JWT verify), errorHandler, notFound, languageResolver
     validators/   # express-validator (or zod) schemas per route
     utils/        # small helpers (jwt sign/verify, asyncHandler, ApiError)
     app.ts        # express app: cors, json, routes, error handler
     server.ts     # listens on PORT, starts Prisma
   prisma/
     schema.prisma
     migrations/
     seed.ts
   tests/          # Jest + Supertest integration tests
   ```
5. **Prisma schema** — choose the provider at project initialization. Prisma
   does not switch a single schema between SQLite and PostgreSQL merely by
   changing `DATABASE_URL`; use PostgreSQL consistently, or maintain separate
   provider-specific schemas and migration plans. Define `User` (and any
   auth-adjacent models) as a starting point. Run
   `npx prisma migrate dev --name init` and `npx prisma generate`.
6. **JWT auth** —
   - `POST /api/v1/auth/register` — hash password with bcrypt, create user,
     return access token (short-lived) + refresh token (httpOnly cookie or
     long-lived body token, matching the frontend's choice).
   - `POST /api/v1/auth/login` — verify credentials, issue tokens.
   - `POST /api/v1/auth/refresh` — rotate refresh token.
   - `POST /api/v1/auth/logout` — invalidate refresh token.
   - `auth` middleware: verify Bearer access token, attach `req.user`.
   - Secrets from `process.env.JWT_SECRET` / `JWT_REFRESH_SECRET` — never
     hardcode; fail fast at boot if missing.
7. **API versioning** — all routers mounted at `/api/v1`. Keep room to add
   `/api/v2` without breaking v1 clients.
8. **Validation** — every route validates body/params/query with express-validator
   (or zod) via its `validators/` file; reject with 400 and a structured error
   body before the controller runs.
9. **Error handling** — central `errorHandler` middleware; controllers/services
   throw `ApiError(status, message)`; async routes wrapped in `asyncHandler`.
   Uniform error body: `{ error: { code, message, details? } }`.
10. **Language handling** — `languageResolver` middleware reads `Accept-Language`
    or a `lang` query/header, defaults to `en`, supports `en` and `my`, stores
    on `req.language`. Services can look up localized messages from a simple
    `messages/en.json` / `messages/my.json` map for user-facing strings (e.g.
    validation and auth error messages).
11. **Tests** — Jest + Supertest, high-value only:
    - Auth happy path: register → login → access protected route with token.
    - Auth failure: wrong password → 401.
    - Validation failure: invalid body → 400 with details.
    - One representative CRUD integration test against a test database (use a
      separate SQLite file or in-memory DB for tests).
    Do NOT exhaustively test every field.
12. **Lint & run** — configure ESLint (typescript-eslint recommended); `npm run
    dev` uses `tsx watch src/server.ts`; `npm test` runs Jest; `npm run build`
    compiles with `tsc`.
13. **Environment** — `.env.example` with `PORT`, `DATABASE_URL`,
    `JWT_SECRET`, `JWT_REFRESH_SECRET`, `CORS_ORIGIN`. Never commit real `.env`.

## Domain overlay

After the generic API foundation is selected, apply the project's domain pack.
The domain pack owns its entities, invariants, state transitions, transaction
boundaries, sensitive-data rules, and high-value integration tests. Keep those
rules out of this reusable starter.

## Output

A runnable Express + TypeScript + Prisma API with JWT auth, versioned routes,
validation, centralized errors, EN/MY message support, and a small passing
Jest/Supertest suite.

## When things differ

If the user's project already exists, do not scaffold — audit the existing
code against this stack and propose a migration plan, one piece at a time.
