---
name: mobile-app-starter
description: Scaffold a new domain-neutral React Native mobile app on Expo + Expo Router + Expo UI + TypeScript + TanStack Query + React Hook Form, with configurable auth, theme, localization, and secure storage. Extend it with the selected project's domain pack. Use when the user asks to start a new mobile app, scaffold a React Native project, bootstrap an Expo app, or build a mobile client for an existing API. This is a build specification to follow step by step, not pre-built code — generate the actual project files yourself.
---

# Mobile App Starter Skill

This skill is domain-neutral. Treat mobile as an optional client for the
selected domain pack, not as a reason to embed one business domain into the
starter. Do not add offline mutation or sensitive-data handling without an
explicit domain and security design.

Scaffold a production-ready React Native mobile app. Do not ship pre-generated
code from this skill — read the steps, then generate fresh files for the
specific project in front of you, adapting names and details to the user's
request. Prefer Expo's official skills (https://docs.expo.dev/skills/) when
available — reference and reuse them rather than reinventing Expo-specific
patterns.

## Stack (author's recommended defaults — confirm with user if they hint at alternatives)

- Language: TypeScript
- Framework: React Native + Expo
- Routing: Expo Router
- Native UI: Expo UI (no dedicated third-party UI library)
- Data fetching: TanStack Query (React Query)
- Forms: React Hook Form (+ zod resolver)
- Auth: JWT
- Extras: theme support with light/dark toggle, English/Myanmar localization
  with translation files, tab layout via Expo Router

If the user asks for bare React Native, React Navigation, or a UI kit
(React Native Paper, NativeBase), follow their request instead.

## Steps

1. **Confirm scope** — project name, whether auth/i18n/theme are wanted, which
   API base URL to point at, package manager.
2. **Scaffold** — `npx create-expo-app@latest <project> --template` (choose the
   TypeScript + Expo Router template), or `npx create-expo-app` then
   `npx expo install expo-router` if starting blank.
3. **Install** via `npx expo install` (keeps versions aligned with the Expo
   SDK): `expo-router`, `@expo/ui` (or the relevant Expo UI packages),
   `@tanstack/react-query`, `react-hook-form`, `@hookform/resolvers`, `zod`,
   `expo-secure-store` (for refresh tokens), `expo-system-ui` (theme), and
   `@react-native-async-storage/async-storage` (for non-sensitive preferences).
4. **Expo Router tab layout** — in `app/(tabs)/_layout.tsx`, define a default
   tab layout with three tabs: Home, Profile, Settings. Icons from `@expo/vector-icons`
   or Expo UI's icon affordances.
5. **Providers** — wrap the root layout (`app/_layout.tsx`) with:
   `QueryClientProvider` → `ThemeProvider` → `AuthProvider` → `LanguageProvider`.
6. **Theme** — light/dark mode via a `ThemeContext` backed by
   `expo-system-ui` / `useColorScheme`, with a manual override toggle persisted
   via `@react-native-async-storage/async-storage`. A `ThemeToggle` component in Settings
   (and optionally header) flips it.
7. **Localization** — `src/i18n/en.json`, `src/i18n/my.json`, and a
   `LanguageContext` providing `t(key)` and `setLanguage('en' | 'my')`.
   Persist choice. All user-facing strings go through translation files —
   never hardcode Burmese in components.
8. **JWT auth** —
   - `AuthContext`: `login`, `register`, `logout`, `getAccessToken`.
   - Access token in memory; refresh token in `expo-secure-store`.
   - Auto-refresh on 401 for React Query requests (query retry / fetch wrapper).
   - Protected routes: use Expo Router's route groups or a guard component so
     unauthenticated users are redirected to the auth stack.
   - Screens: Login, Register, Home, Profile (protected), Settings (protected).
9. **Data fetching** — TanStack Query for all API calls; base URL from an env
   config file (`expo-constants` extra or `.env` with `EXPO_PUBLIC_API_URL`).
10. **Forms** — React Hook Form + zod for Login/Register; show validation
    errors inline.
11. **Tests** — keep minimal for mobile (the book prioritizes behavior over
    exhaustive mobile tests): one Jest test for the auth context reducer /
    token logic if pure functions exist; otherwise defer testing to the
    backend + a Detox/E2E layer the user can add later.
12. **Run** — `npx expo start`; verify it boots (Expo Go or simulator). Do not
    require the user to install Android Studio/Xcode unless they ask to run on
    a simulator — Expo Go on a phone on the same Wi-Fi is enough for a smoke
    test.
13. **Do not** set up EAS builds / App Store publishing unless asked (that's
    deployment territory — see the `deployment` skill).

## Domain overlay

Apply the selected domain pack's mobile workflows, roles, device capabilities,
and sensitive-data rules. Scanner, camera, file, or offline features require
explicit permission, secure storage, bounded retries, and failure handling.

## Output

A runnable Expo + Expo Router + TypeScript mobile app with tab layout, JWT
auth flow, theme toggle, EN/MY localization, and React Query wiring.

## When things differ

If the user's project already exists, do not scaffold — audit it against this
stack and propose a migration plan, one piece at a time.
