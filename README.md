# AI Tutor — Generative AI Learning App

AI Tutor is a frontend starter for a learning app focused on Generative AI. It provides public landing and account pages, separate learner and administrator workspaces, and an administrator learner-management preview.

## Frontend status

The current frontend is a visual and interaction prototype. It does not call a backend, authenticate users, or save account details. Registration redirects to learner sign-in; sign-in routes to the learner or administrator workspace based on the selected role. The learner-management CRUD screen uses sample records held in React state and resets on refresh.

## Run the frontend

Requirements: Node.js and npm.

From the repository root:

```powershell
cd frontend/genai-frontend
npm install
npm run dev
```

Open the local URL printed by Vite. Useful checks:

```powershell
npm run lint
npm run build
```

## Pages and routes

| Route | Page |
| --- | --- |
| `/` | Public AI Tutor landing page |
| `/register` | Learner registration for students and working professionals |
| `/login` | Learner or administrator sign-in preview |
| `/admin/login` | Administrator sign-in preview |
| `/learner` | Learner home |
| `/learner/profile` | Learner profile preview |
| `/learner/topics` | Generative AI topics |
| `/learner/progress` | Learner progress preview |
| `/admin` | Administrator home |
| `/admin/learners` | Learner records with in-memory create, read, update, and delete |
| `/admin/topics` | Administrator topic preview |
| `/admin/progress` | Administrator progress preview |
| `/admin/profile` | Administrator profile preview |

The learner navigation includes Home, Profile, GenAI, Progress, and Sign out. The administrator navigation includes those sections plus Learners.

## Reuse the frontend in another React project

1. Copy the `frontend/genai-frontend` project, or copy its `src` folder into an existing React + Vite app.
2. Keep the shared components in `src/components/` and the public, learner, and admin pages in their matching `src/pages/` folders.
3. If copying into an existing app, merge `src/App.jsx`, `src/App.css`, and `src/index.css` with the existing files, and make sure the app entry point imports `App`.
4. Install the project dependencies with `npm install`, start Vite with `npm run dev`, and test the public, learner, and admin routes.
5. Customize the GenAI topics, page content, registration fields, and styles for your course or project.

The route selection currently lives in `src/App.jsx` and uses browser paths without a routing package. Vite supports direct navigation to these frontend routes in development. When deploying to a static host, configure it to serve `index.html` for these paths.

## Suggested next steps for students

1. Agree on the learner and administrator workflows and the data each page needs.
2. Define FastAPI request and response contracts for registration, sign-in, learner profiles, GenAI content, and progress.
3. Add a frontend API client configured with a Vite environment variable such as `VITE_API_BASE_URL`.
4. Replace the preview redirects and in-memory CRUD state with API requests, loading states, and visible error handling.
5. Add authenticated route protection and enforce roles in the backend. Do not treat frontend role selection as authorization.
6. Never store passwords in frontend code or commit credentials to the repository.

## Project structure

```text
frontend/genai-frontend/
  src/
    components/       Shared brand, icons, and role navigation styles
    pages/
      public/         Landing, registration, sign-in, and public navbar
      learner/        Learner pages and learner navbar
      admin/          Admin pages, learner CRUD preview, and admin navbar
    App.jsx           Frontend path-to-page selection
    App.css           Shared page and responsive styles
    index.css         Global styles
```

For frontend-specific setup and scripts, see [`frontend/genai-frontend/README.md`](./frontend/genai-frontend/README.md).
