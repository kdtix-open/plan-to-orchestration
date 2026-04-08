# Project Scope: Plan to Project to Backlog Orchestration
Priority: P0
Size: L

## Vision

Prove the end-to-end plan -> project -> backlog -> pipeline -> orchestration path in a
disposable sandbox before reusing the same operating model for
`repo-orchestrator`.

## Business Problem & Current State

The sandbox backlog currently exists as GitHub issues with partial template content,
which makes the flow hard to regenerate, review, or reuse. We need one checked-in plan
that captures the same hierarchy and intent so the repository can recreate the backlog
deterministically and use it as a proving ground for the larger orchestration effort.

## Success Criteria

- A single markdown plan in this repository can regenerate the sandbox backlog without
  manual rewriting.
- The checked-in plan covers sandbox setup, backlog generation, local execution, review,
  approval, cleanup, and dogfooding on `repo-orchestrator`.
- The plan stays aligned with the GitHub backlog shape of 1 scope, 1 initiative, 5
  epics, 12 stories, and 24 tasks.

## In-Scope Capabilities

- Provision the sandbox repository and GitHub Project used for experimentation.
- Describe the work needed to generate a backlog from the canonical plan.
- Capture the host bridge, planner, connection-state, review, approval, and cleanup
  workflow needed for orchestration.
- Reserve a final dogfooding phase that applies the sandbox-proven workflow to
  `repo-orchestrator`.

## Assumptions

- The sandbox remains disposable and can optimize for fast learning over backward
  compatibility.
- GitHub issue types, project fields, and labels are available in the target org before
  backlog generation runs.
- Local execution uses Codex, Copilot, and Claude through host-aware bridging rather
  than assuming every executable is visible inside Docker.

## Out of Scope

- Shipping the full `repo-orchestrator` product inside this repository.
- General-purpose backlog generation for unrelated repositories before the sandbox
  workflow is proven.
- Replacing human approval checkpoints with a fully autonomous merge flow.

## MoSCoW Classification

- Must Have: A parseable canonical plan that reproduces the sandbox backlog structure.
- Must Have: Sandbox stories that prove backlog generation, local execution, review,
  approval, cleanup, and dogfooding.
- Should Have: Reusable action and connection-state patterns that can move into
  `repo-orchestrator` later.
- Could Have: Additional follow-on plans once the initial dogfooding path is stable.
- Won't Have: Broad multi-repo rollout before the sandbox path is verified.

## Initiative Summary

- Initiative: Sandbox-First Repo Orchestration Proving
- Goal: Use `kdtix-open/plan-to-orchestration` and
  `testing-plan-to-orchestration` as the proving ground for the full orchestration path.

## Initiative: Sandbox-First Repo Orchestration Proving
Priority: P0
Size: L

### Objective

Use `kdtix-open/plan-to-orchestration` and `testing-plan-to-orchestration` as the
primary proving ground for backlog generation, repo connection, local execution,
review, approval, and post-merge cleanup.

### Success Criteria

- The sandbox project can be created and populated from this checked-in plan.
- The sandbox proves the orchestration path before the same flow is attempted on
  `repo-orchestrator`.
- Each epic leaves behind a reusable artifact, contract, or behavior that can be
  transferred to the real orchestrator.

### Epic Map

- Provision the sandbox repo and GitHub project.
- Make local worker and reviewer execution available from Docker.
- Upgrade Planner into an action-oriented orchestrator.
- Complete pipeline orchestration through review, approval, and cleanup.
- Dogfood the proven workflow on `repo-orchestrator`.

### Epic: Provision the sandbox repo and GitHub project
Priority: P0
Size: M

This epic establishes the disposable proving ground and the GitHub Project metadata
required for plan-to-project automation.

#### Story: Provision the sandbox repository and local clone
Priority: P0
Size: S

Create the sandbox repository footprint and ensure the local checkout matches the public
repo that the automation will target.

##### Task: Create the public sandbox repo `kdtix-open/plan-to-orchestration`
Priority: P0
Size: XS

Create the sandbox repository in the `kdtix-open` organization with the visibility,
ownership, and naming needed for experimentation.

##### Task: Clone the sandbox repo to `/Users/ckreager/repos/kdtix/plan-to-orchestration`
Priority: P0
Size: XS

Establish the local working copy used by Codex, tests, and plan-to-project runs so the
repo path is stable across follow-on tasks.

#### Story: Prepare the sandbox project for plan-to-project automation
Priority: P0
Size: S

Create the GitHub Project scaffolding and required metadata so the automation scripts can
set fields and issue types without manual cleanup.

##### Task: Create GitHub Project `testing-plan-to-orchestration`
Priority: P0
Size: XS

Create the sandbox GitHub Project that will hold the generated backlog and pipeline
state for the proving run.

##### Task: Configure required project fields and issue types for automation
Priority: P0
Size: XS

Ensure the org and project expose the expected issue types plus `Priority`, `Size`, and
`Status` fields so preflight checks pass cleanly.

#### Story: Generate the sandbox backlog from the canonical plan
Priority: P0
Size: S

Turn the checked-in markdown plan into the source of truth for backlog generation and
verify that the generated issues match the intended sandbox hierarchy.

##### Task: Make the canonical plan parseable by `skill-plan-to-project`
Priority: P0
Size: XS

Author a markdown plan that follows the documented hierarchy, priorities, sizes, and
task nesting expected by the parser.

##### Task: Run the sandbox backlog generation workflow and validate created issues
Priority: P0
Size: XS

Execute the plan-to-project workflow against the sandbox project and confirm that issue
creation, parent-child relationships, field assignment, and queue generation all work.

### Epic: Make local worker and reviewer execution available from Docker
Priority: P0
Size: L

This epic makes host-installed AI tooling available to the sandbox runtime without
requiring every executable to be present inside the container.

#### Story: Add a host-side bridge for built-in local agents
Priority: P0
Size: M

Introduce a host bridge that can discover and invoke local agent executables from a
Dockerized sandbox.

##### Task: Expose authenticated host discovery and execute endpoints for `codex`, `copilot`, and `claude`
Priority: P0
Size: S

Expose host-side APIs that report installed local agents and proxy command execution for
the supported built-in providers.

##### Task: Route built-in local execution through the host bridge when the executable is not visible in-container
Priority: P0
Size: S

Teach the runtime to fall back to the host bridge when the container cannot directly see
the local executable for a built-in provider.

#### Story: Publish runtime-aware provider status across API and UI
Priority: P0
Size: M

Expose enough provider metadata for the UI and orchestration layer to explain what is
available, where it runs, and why.

##### Task: Extend provider runtime contracts with runtime scope, bridge state, resolved executable, and availability reason
Priority: P0
Size: S

Expand provider contracts so callers can distinguish direct in-container execution from
host-bridged execution and show the reason when a provider is unavailable.

##### Task: Show host-detected and bridge-configured agent availability in Agent Assignments
Priority: P0
Size: S

Surface the runtime-aware provider state in the assignment experience so workers and
reviewers can be selected with confidence.

### Epic: Upgrade Planner into an action-oriented orchestrator
Priority: P0
Size: L

This epic moves Planner from passive recommendation text toward explicit orchestration
actions that can drive the dashboard, voice, and MCP flows.

#### Story: Support explicit planner intents that override passive recommendations
Priority: P0
Size: M

Planner responses should be able to request concrete next steps instead of relying on a
human to translate recommendations into actions.

##### Task: Parse and execute planner actions such as assign worker and start ready issue
Priority: P0
Size: S

Introduce an action format that can be interpreted and executed by the orchestration
layer for high-confidence planner intents.

##### Task: Return planner answers with structured follow-up actions
Priority: P0
Size: XS

Return planner output with an action payload that the client can render and execute
alongside the natural-language explanation.

#### Story: Unify UI, Planner, Voice, and MCP automation around shared actions
Priority: P0
Size: M

Shared actions keep the orchestration model consistent across dashboard clicks, planner
responses, voice commands, and MCP calls.

##### Task: Publish a shared action registry for dashboard, planner, and voice actions
Priority: P0
Size: S

Define a registry of orchestration actions that all interaction surfaces can reference
without creating divergent semantics.

##### Task: Reuse the shared action registry from voice and planner flows instead of duplicating action logic
Priority: P0
Size: S

Refactor the planner and voice flows to call the shared registry instead of maintaining
parallel action implementations.

### Epic: Complete pipeline orchestration through review, approval, and cleanup
Priority: P0
Size: L

This epic fills in the repository connection and pipeline state behavior needed to run a
full sandbox workflow from assignment through approval and cleanup.

#### Story: Make repository connection actions state-driven
Priority: P0
Size: M

Repository connection controls should reflect actual workflow state so the UI only
offers valid next steps.

##### Task: Add a state-driven primary CTA contract for connector repository summaries
Priority: P0
Size: S

Define a repository-summary contract that chooses the correct primary action based on
connection and workflow state.

##### Task: Render `Connect`, `Configure`, `Open Repo Dashboard`, and `Reconnect` in the Connections Hub only when appropriate
Priority: P0
Size: S

Apply the state-driven CTA contract in the Connections Hub so users see the right
connection action without guesswork.

#### Story: Separate worker, reviewer, approval, and post-merge concerns
Priority: P0
Size: M

The pipeline state machine must explicitly separate assignment, review, approval, merge,
cleanup, and human pause states so each step can be reasoned about independently.

##### Task: Track review surface and approval mode explicitly in workflow state
Priority: P0
Size: S

Persist workflow fields that describe where review happens and whether approval is human
or automated.

##### Task: Model remediation, approval, merge-gate, merge, cleanup, and human-approval pause states
Priority: P0
Size: S

Expand the workflow state machine to capture the remaining post-review lifecycle needed
for orchestration.

#### Story: Preserve reviewer-only automation boundaries
Priority: P0
Size: S

Reviewer automation must remain read-focused so code-changing authority stays with the
assigned worker and explicit approval flow.

##### Task: Keep reviewer sessions read-focused while worker sessions retain code-changing authority
Priority: P0
Size: XS

Codify the distinction between reviewer and worker capabilities so review automation
cannot silently mutate repository state.

##### Task: Verify automated approval remains separate from both worker and reviewer sessions
Priority: P0
Size: XS

Ensure approval decisions remain their own orchestration concern instead of being folded
into worker or reviewer execution.

### Epic: Dogfood the proven workflow on repo-orchestrator
Priority: P1
Size: M

After the sandbox path is working, apply the same backlog and local execution workflow
to `repo-orchestrator` to validate transferability.

#### Story: Reuse the sandbox-proven plan-to-project workflow on the real backlog
Priority: P1
Size: S

Prove that the canonical-plan workflow can move beyond the sandbox and operate on real
planning documents and backlogs.

##### Task: Convert additional `/docs/plans` documents into `repo-orchestrator` project issues
Priority: P1
Size: S

Run the same backlog-generation flow against the real planning documents in
`repo-orchestrator`.

##### Task: Validate the same orchestration path against `kdtix-open/agent-project-queue`
Priority: P1
Size: S

Confirm that the proven plan-to-project behavior also works when the target backlog is
`kdtix-open/agent-project-queue`.

#### Story: Run the real repo with local Codex worker and local Copilot reviewer
Priority: P1
Size: S

Use the sandbox-proven local execution model on the real orchestrator repository before
calling the broader effort complete.

##### Task: Connect the local `sdlc-automated` clone to `repo-orchestrator`
Priority: P1
Size: XS

Attach the local working clone for the real repository so the orchestrator can act on it
with the same connection model used in the sandbox.

##### Task: Assign Codex as local worker and `gh copilot` as local reviewer for dogfooding
Priority: P1
Size: XS

Run the real dogfooding pass with Codex as the code-changing worker and `gh copilot` as
the local reviewer so the role boundaries are exercised end to end.
