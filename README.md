# Skills

Agent skills I use and recommend. **References only**: each entry points at the
skill in its own repo, pinned to a commit. Nothing here is a copy.

`catalog.json` is the source of truth; this table is generated from it
(`python3 scripts/readme.py`). Changes go through pull requests, see
[CONTRIBUTING.md](CONTRIBUTING.md).

## catalog.json

A list of objects:

| Field | Meaning |
|---|---|
| `name` | Skill name, as in its `SKILL.md` |
| `source` | `{ "repo": GitHub URL, "path": folder holding SKILL.md ("." for the root) }` |
| `ref` | Pinned commit (40-char SHA) the entry was checked at |
| `install` | Exact install command |
| `tags` | Categories for filtering, e.g. UI, Design, Animation, Code Quality, Architecture, Testing, Tooling, Writing, Workflow |
| `agents` | Agents it works with: `claude`, `codex` |
| `why` | One line: why it's worth having |
| `tokens` | Approximate size of `SKILL.md` at `ref` (bytes / 4) |

## Skills

| Skill | Tags | Why | Tokens |
|---|---|---|---:|
| [100x](https://github.com/DeadInternetStudios/100x-engineer-skill/tree/c14a9a6d9400f3e09e4595332f3e416475c60837/skills/100x) | Workflow, Testing | Brief to a finished, reviewed, screenshot-proven build in one thread (needs the 100x tool). | 5312 |
| [animate](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/animate) | Animation, UI | Builds motion in the right order: whether to animate, then curve, duration, interruption. | 3030 |
| [animate-expo](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/animate-expo) | Animation, Mobile | The same motion discipline for React Native and Expo. | 4512 |
| [animation-performance](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/animation-performance) | Animation, Performance | Finds why an animation drops frames and keeps it composite-only. | 3500 |
| [animation-vocabulary](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/animation-vocabulary) | Animation, Design | Names the motion effect I can only describe, so I can prompt for it. | 3341 |
| [apple-design](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/apple-design) | Design, Animation, UI | Apple's fluid, physical interaction rules translated for the web. | 5713 |
| [architect](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/architect) | Architecture | Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. | 180 |
| [arena](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/arena) | Workflow | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. | 1150 |
| [ask-emil](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/ask-emil) | Design, Tooling | Router that picks the right Emil skill for the situation. | 1314 |
| [ask-sonner](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/ask-sonner) | UI | Everything about Sonner toasts, including the usual breakages. | 1832 |
| [automate-me](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/automate-me) | Workflow, Tooling | Captures how I work into a mode skill agents follow. | 1818 |
| [benchmark-checklist](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/benchmark-checklist) | Performance, Testing | Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report or act on it. | 1242 |
| [better-accessibility](https://github.com/jakubkrehel/skills/tree/0a657eaee0c43cbc6ec32ccb92abe9a946c972a6/skills/better-accessibility) | UI, Accessibility | Keyboard, focus, ARIA and WCAG 2.2 fixes. | 2620 |
| [better-colors](https://github.com/jakubkrehel/skills/tree/0a657eaee0c43cbc6ec32ccb92abe9a946c972a6/skills/better-colors) | Design, UI | Palettes, semantic tokens and contrast checks. | 1702 |
| [better-interface](https://github.com/jakubkrehel/skills/tree/0a657eaee0c43cbc6ec32ccb92abe9a946c972a6/skills/better-interface) | UI, Design | One ranked report across a11y, layout, copy, type, color and motion. | 2194 |
| [better-layout](https://github.com/jakubkrehel/skills/tree/0a657eaee0c43cbc6ec32ccb92abe9a946c972a6/skills/better-layout) | UI, Design | Layouts that hold up resized, translated or mirrored. | 1918 |
| [better-motion](https://github.com/jakubkrehel/skills/tree/0a657eaee0c43cbc6ec32ccb92abe9a946c972a6/skills/better-motion) | Animation, UI | Exact values for enters, exits and shared-layout motion. | 3655 |
| [better-typography](https://github.com/jakubkrehel/skills/tree/0a657eaee0c43cbc6ec32ccb92abe9a946c972a6/skills/better-typography) | UI, Design | Type scale, spacing, wrapping and font features. | 2877 |
| [better-ui](https://github.com/jakubkrehel/skills/tree/0a657eaee0c43cbc6ec32ccb92abe9a946c972a6/skills/better-ui) | UI | Radius, optical alignment, shadows and icon states. | 1312 |
| [better-writing](https://github.com/jakubkrehel/skills/tree/0a657eaee0c43cbc6ec32ccb92abe9a946c972a6/skills/better-writing) | Writing, UI | Interface copy that tells people what to do next. | 2181 |
| [blast-radius](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/blast-radius) | Testing, Code Quality | Find what a change could break somewhere else before it ships, beyond the diff, and prove the one fact it's safe because of by running real code instead of writing it up. | 955 |
| [break-ui](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/break-ui) | UI, Testing | Stress-tests a component with worst-case data before users do. | 3665 |
| [brief-to-tasks](https://github.com/julianoczkowski/designer-skills/tree/c259656c76d9758d7ead46b0d2f125cbe84f8665/brief-to-tasks) | Workflow, Design | Splits a design brief into vertical, buildable slices. | 1027 |
| [bro](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/bro) | Writing | Restate the last message in plain human language, with no jargon. | 67 |
| [choreograph](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/choreograph) | Animation | Makes several moving parts read as one intentional motion. | 3916 |
| [correct](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/correct) | Code Quality, Tooling | Find the mistakes agents keep repeating in this repo and make each one impossible. | 620 |
| [create-formal-verification-skill](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/create-formal-verification-skill) | Testing | Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language, with whichever verification tool fits. | 1406 |
| [create-verification-skill](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/create-verification-skill) | Testing | Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. | 1633 |
| [design-brief](https://github.com/julianoczkowski/designer-skills/tree/c259656c76d9758d7ead46b0d2f125cbe84f8665/design-brief) | Design, Workflow | Interviews me into a real design brief before building. | 1442 |
| [design-flow](https://github.com/julianoczkowski/designer-skills/tree/c259656c76d9758d7ead46b0d2f125cbe84f8665/design-flow) | Design, Workflow | Runs the whole designer skill set in order, brief to review. | 1840 |
| [design-review](https://github.com/julianoczkowski/designer-skills/tree/c259656c76d9758d7ead46b0d2f125cbe84f8665/design-review) | Design, UI | Structured critique against the brief: hierarchy, consistency, a11y. | 3413 |
| [design-tokens](https://github.com/julianoczkowski/designer-skills/tree/c259656c76d9758d7ead46b0d2f125cbe84f8665/design-tokens) | Design, UI | Light and dark token sets from a chosen aesthetic. | 1767 |
| [deslop](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/cursor-team-kit/skills/deslop) | Code Quality | Strips AI-generated slop from a diff. | 180 |
| [emil-design-eng](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/emil-design-eng) | Design, UI, Animation | The invisible polish details that make an interface feel great. | 7064 |
| [excalidraw-diagram](https://github.com/coleam00/excalidraw-diagram-skill/tree/8646fcc9f74f38539c6cdb4c969723336a96ddcd) | Writing, Design | Diagrams that make an argument, as Excalidraw files. | 6120 |
| [figure-it-out](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/figure-it-out) | Workflow, Architecture | Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. | 1021 |
| [find-animation-opportunities](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/find-animation-opportunities) | Animation | Read-only scan for places that should move, and why the rest shouldn't. | 2471 |
| [find-skills](https://github.com/vercel-labs/skills/tree/fc1cc73bceaeba2ffa1d1d8f8a0096663f504c6b/skills/find-skills) | Tooling | Searches the open skills ecosystem when I need a capability. | 1368 |
| [frontend-design](https://github.com/julianoczkowski/designer-skills/tree/c259656c76d9758d7ead46b0d2f125cbe84f8665/frontend-design) | Design, UI | Distinctive frontends instead of generic AI output. | 2955 |
| [gestures](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/gestures) | Animation, UI, Mobile | Drag, swipe and sheets that track the finger 1:1 and stay interruptible. | 2367 |
| [grill-me](https://github.com/julianoczkowski/designer-skills/tree/c259656c76d9758d7ead46b0d2f125cbe84f8665/grill-me) | Workflow, Architecture | Stress-tests a plan by interviewing me branch by branch. | 265 |
| [how](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/how) | Architecture | Code walkthroughs and 'where should this live' answers before a change. | 302 |
| [impeccable](https://github.com/pbakaus/impeccable/tree/d94baf8aebc4a470f0e81cddcb0795d7bf4b76a8/.agents/skills/impeccable) | Design, UI | Design, critique and polish frontends, with a hook that catches slop. | 3208 |
| [improve-animations](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/improve-animations) | Animation, Code Quality | Audits all motion code and writes fix plans other agents can execute. | 2166 |
| [improve-codebase-architecture](https://github.com/mattpocock/skills/tree/3744ea927a04433bce380acf70dcb4e7aa18c217/skills/engineering/improve-codebase-architecture) | Architecture | Finds deepening opportunities and grills through the one I pick. | 1492 |
| [in-your-own-words](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/in-your-own-words) | Workflow | Restate in your own words what you think the user's goals are and what problem they're trying to solve. | 79 |
| [information-architecture](https://github.com/julianoczkowski/designer-skills/tree/c259656c76d9758d7ead46b0d2f125cbe84f8665/information-architecture) | Design, Architecture | Navigation, hierarchy and flows before visuals. | 1196 |
| [interrogate](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/interrogate) | Code Quality | Adversarial, multi-model review that finds blind spots. | 578 |
| [ketchup](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/ketchup) | Workflow | Catch the user up on what changed in this chat since their last message, in plain words and small visuals. | 1606 |
| [ketchup-video](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/ketchup-video) | Workflow | Catch the user up like /ketchup, with a short subtitled video of slides for what happened and the waiting calls as text under it. | 972 |
| [learn-taste](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/learn-taste) | Design, Workflow | Turns my design corrections into durable rules instead of repeating them. | 2313 |
| [maintain-formal-verification-skill](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/maintain-formal-verification-skill) | Testing | Brings formal verification back in line after the code changes. | 1753 |
| [maintain-verification-skill](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/maintain-verification-skill) | Testing | Periodic pass that keeps a project's verification skill and feature map honest: parallel source readers per feature, one live session driving every feature, at most one PR of proven corrections. | 1230 |
| [make-bot-ui](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/make-bot-ui) | UI | Custom UIs that wake a Grok Bot over a webhook. | 1162 |
| [migrate-oxlint-config](https://github.com/cloudflare/oxlint-config/tree/4dd1bb82e63eac925f31917f22d09a8650b26bd5/skills/migrate-oxlint-config) | Tooling, Code Quality | Moves a JS/TS project to Cloudflare's oxlint config, one commit per rule. | 689 |
| [mobile-native](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/mobile-native) | Mobile, UI | The CSS and meta fixes that make a web app feel installed on a phone. | 4226 |
| [no-comments](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/no-comments) | Code Quality | Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints. | 667 |
| [no-prose](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/no-prose) | Code Quality, Writing | Audit unstructured agent-facing prose, replace enforceable rules with code, types, lints, and tests, and prune remaining text by blinded ablation. | 1083 |
| [pick-ui-library](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/pick-ui-library) | UI, Architecture | A curated answer to 'which library for this?' on the frontend. | 1182 |
| [poteto-help](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/poteto-help) | Tooling | Picks the right pstack skill, playbook or principle for a task. | 3990 |
| [poteto-mode](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/poteto-mode) | Workflow | poteto's agent style for concise, detailed responses, deliberate subagents, unslopped prose, simple code, and verified work. | 2810 |
| [principle-attack-the-premise](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-attack-the-premise) | Principles | Write the premise down and test it directly before you write another fix that assumes it. | 240 |
| [principle-boundary-discipline](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-boundary-discipline) | Principles | Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions. | 228 |
| [principle-build-the-lever](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-build-the-lever) | Principles | Build the tool that does it or proves it (codemod, script, generator, or a skill your subagents follow) instead of working by hand. | 282 |
| [principle-encode-lessons-in-structure](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-encode-lessons-in-structure) | Principles | Encode the rule as a lint, metadata flag, runtime check, or script instead of more text. | 140 |
| [principle-exhaust-the-design-space](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-exhaust-the-design-space) | Principles | Build 2-3 competing prototypes and compare side by side before committing. | 99 |
| [principle-experience-first](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-experience-first) | Principles | Choose user delight over implementation convenience; ship fewer polished features over more rough ones. | 296 |
| [principle-explain-the-number](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-explain-the-number) | Principles | Find what limits a measured number before trusting or reporting it. | 300 |
| [principle-fix-root-causes](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-fix-root-causes) | Principles | Trace each symptom to the first place things went wrong and fix it there. | 265 |
| [principle-foundational-thinking](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-foundational-thinking) | Principles | Get the data structures right so downstream code becomes obvious. | 202 |
| [principle-guard-the-context-window](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-guard-the-context-window) | Principles | Route bulk to subagents; keep summaries in the main thread, not raw payloads. | 130 |
| [principle-laziness-protocol](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-laziness-protocol) | Principles | Bias toward deletion and the smallest change that solves the problem. | 138 |
| [principle-make-operations-idempotent](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-make-operations-idempotent) | Principles | Converge to the same end state regardless of partial prior runs. | 263 |
| [principle-migrate-callers-then-delete-legacy-apis](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-migrate-callers-then-delete-legacy-apis) | Principles | Migrate callers and delete the old API in the same wave instead of preserving compatibility layers. | 159 |
| [principle-minimize-reader-load](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-minimize-reader-load) | Principles | Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope. | 251 |
| [principle-model-the-domain](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-model-the-domain) | Principles | Model the domain when logic is stateful or branches a lot. | 259 |
| [principle-never-block-on-the-human](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-never-block-on-the-human) | Principles | Don't ask permission for reversible work; do it. | 228 |
| [principle-outcome-oriented-execution](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-outcome-oriented-execution) | Principles | Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code. | 270 |
| [principle-prove-it-works](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-prove-it-works) | Principles | Verify against the real artifact before calling it done. | 192 |
| [principle-redesign-from-first-principles](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-redesign-from-first-principles) | Principles | Redesign from first principles when a new requirement lands. | 190 |
| [principle-separate-before-serializing-shared-state](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-separate-before-serializing-shared-state) | Principles | Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant. | 237 |
| [principle-sequence-verifiable-units](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-sequence-verifiable-units) | Principles | Break work into small units that each end in a verifiable state. | 221 |
| [principle-subtract-before-you-add](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-subtract-before-you-add) | Principles | Remove dead code, redundant validators, and stub references first, then build on the simpler base. | 227 |
| [principle-test-behavior-not-implementation](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-test-behavior-not-implementation) | Principles | Assert what the code's users can observe, so that the test fails when that behavior breaks and keeps passing when only the internals change. | 352 |
| [principle-type-system-discipline](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/principle-type-system-discipline) | Principles | Make illegal states unrepresentable and parse external data at boundaries. | 259 |
| [prototype](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/prototype) | Design, UI | Several genuinely different versions behind a live picker. | 2024 |
| [recall](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/recall) | Workflow | Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. | 1294 |
| [reflect](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/reflect) | Workflow | Mine the active transcript for durable learnings and route each to a concrete edit on an existing skill. | 349 |
| [reframe](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/reframe) | Writing | Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then rewrite their description with them. | 332 |
| [remove-animations](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/remove-animations) | Animation, Performance | Subtracts motion that makes the app feel slow. | 2889 |
| [review-animations](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/review-animations) | Animation, Code Quality | A strict craft-bar review of motion code. | 2077 |
| [setup-pstack](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/setup-pstack) | Tooling | Chooses which models pstack uses per role and at what budget. | 2188 |
| [sharpen](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/sharpen) | Workflow | Make a task deeper, not bigger, then rewrite the prompt. | 204 |
| [show-me-your-work](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/show-me-your-work) | Workflow | Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, result). | 1630 |
| [statechart](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/statechart) | Testing | Checks TLA+ or Lean models and draws them as Mermaid. | 3324 |
| [supabase](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase) | Data, Tooling | Correct Supabase usage across auth, RLS, functions and debugging. | 3577 |
| [supabase-postgres-best-practices](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices) | Data, Architecture | Postgres schema, RLS and query rules to load before touching a database. | 808 |
| [swarm](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/swarm) | Workflow | Fans out parallel workers and returns one report. | 680 |
| [tdd](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/tdd) | Testing | Test-first only where a cheap local test target exists. | 786 |
| [teach](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/teach) | Writing | Explains a body of work so a person actually understands it. | 1342 |
| [technical-writing](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/technical-writing) | Writing | Layered technical-writing standard: Diátaxis structure, Google developer style sentences, STE instruction rules, Global English syntax. | 1109 |
| [thermo-nuclear-code-quality-review](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/cursor-team-kit/skills/thermo-nuclear-code-quality-review) | Code Quality, Architecture | The harshest maintainability review: abstractions, giant files, spaghetti. | 3109 |
| [typescript-best-practices](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/typescript-best-practices) | Code Quality | TypeScript rules loaded whenever a .ts/.tsx file is touched. | 691 |
| [unslop](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/unslop) | Writing | Cut AI tells from any writing. | 595 |
| [why](https://github.com/cursor/plugins/tree/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/why) | Architecture | Cited answers to 'why does it work this way' from history and decisions. | 138 |
| [write-swift](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/write-swift) | Code Quality | Modern Swift 6: concurrency, value types, API design. | 10694 |
