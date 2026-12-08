---
name: frontend-starter
description: Scaffold a new domain-neutral frontend project on Vite + React + TypeScript + Vitest + TanStack Query + React Router + React Hook Form + shadcn/ui (Tailwind CSS) + Lucide Icons, with configurable authentication, theme, and localization. Extend it with the selected project's domain pack. Use when the user asks to start a new frontend project, scaffold a React app, bootstrap an SPA, or set up a project with this stack. This is a build specification to follow step by step, not pre-built code — generate the actual project files yourself.
---

# Frontend Starter Skill

This skill is domain-neutral. Read the selected domain pack before creating
screens, workflows, permissions, or user-facing terminology. Domain behavior
must not be hardcoded into the reusable starter.

Scaffold a production-ready frontend project. Do not ship pre-generated code
from this skill — read the steps, then generate fresh files for the specific
project in front of you, adapting names and details to the user's request.

## Stack (author's recommended defaults — confirm with user if they hint at alternatives)

- Language: TypeScript
- Framework: React
- Build tool: Vite
- Test library: Vitest (+ @testing-library/react)
- Data fetching: TanStack Query (react-query)
- Routing: React Router
- Forms: React Hook Form (+ zod resolver)
- UI: shadcn/ui (Tailwind CSS)
- Icons: Lucide Icons
- Auth: JWT (access token + refresh token)
- Extras: light/dark mode toggle, English/Myanmar localization with translation files

If the user asks for Next.js, MUI, Auth0/Clerk, or a different library, follow
their request instead — this stack is a default, not a mandate.

## Steps

1. **Confirm scope** — ask (or infer from the request) the project name, whether
   they want auth, i18n, and theme toggle included, and any package manager
   preference (npm / pnpm / yarn / bun).
2. **Scaffold with Vite** — `npm create vite@latest <project> -- --template react-ts`
   (or the equivalent for the chosen package manager).
3. **Install dependencies** in one pass:
   ```
   npm i react-router @tanstack/react-query react-hook-form @hookform/resolvers zod lucide-react next-themes
   npm i -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/jest-dom @testing-library/user-event tailwindcss @tailwindcss/vite
   ```
4. **Configure Tailwind** via the Vite plugin (`@tailwindcss/vite`) and a global
   `index.css` with `@import "tailwindcss";`.
5. **Install shadcn/ui** per current official docs (`npx shadcn@latest init`,
   then `npx shadcn@latest add <components>`). Pull in at least: button, input,
   card, dropdown-menu, form, label, toast/sonner.
6. **Set up providers** in `main.tsx` / `App.tsx`, in this order:
   `QueryClientProvider` → `ThemeProvider` (next-themes) → `AuthProvider`
   (JWT context) → `LanguageProvider` (i18n context) → `BrowserRouter` → `AppRoutes`.
7. **Theme toggle** — use `next-themes` with `class` strategy; a `ThemeToggle`
   component in the header switches light/dark and persists to localStorage.
8. **Localization** — create `src/i18n/en.json`, `src/i18n/my.json`, and a
   lightweight `LanguageContext` (or `i18next` if the user prefers a library).
   Provide a `LanguageToggle` (EN/MY). Default language: English unless the user
   says otherwise. All user-facing strings go through the translation files —
   never hardcode Burmese in components.
9. **JWT auth** — implement `AuthContext` with:
   - `login(email, password)` → POST to your auth API, store access token in
     memory (or short-lived cookie) and refresh token in an httpOnly cookie or
     secure storage.
   - `register(...)`, `logout()`, `getAccessToken()`.
   - Automatic refresh-on-401 interceptor for TanStack Query.
   - `ProtectedRoute` wrapper for authenticated pages.
   - Pages: Login, Register, Profile (protected), Settings (protected), Home.
10. **Layout** — default empty layout with a header (app name, nav links, theme
    toggle, language toggle, login/logout state) and routes for Home, Profile,
    Settings.
11. **Tests** — write a small, high-value Vitest suite:
    - Render smoke test for Home.
    - Auth context test: login success/failure, token refresh path.
    - Theme toggle test: class flips between light/dark.
    - Form test: login form validation errors surface correctly.
    Do NOT aim for exhaustive coverage — only critical behavior.
12. **Run it** — `npm run dev` and confirm the app boots; `npm test` and confirm
    the suite passes. Fix anything broken before declaring done.
13. **Do not** create a Git repo or push unless the user asks (see the
    deployment skill and the project's GIT_WORKFLOW.md for repo conventions).

## Domain overlay

Map the selected domain pack's workflows to routes, screens, forms, reports,
and permission-aware UI. Frontend checks improve usability but never replace
backend authorization, database constraints, or transaction safety.

## Output

A runnable Vite + React + TypeScript project with the full stack wired, JWT
auth flow, theme toggle, EN/MY localization, and a small passing test suite.

## When things differ

If the user's project already exists, do not scaffold — instead audit the
existing code against this stack and propose a migration plan, one piece at a
time.
