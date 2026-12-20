---
name: recover-canonical-context
description: >-
  Recover canonical project context when an answer or downstream task depends
  on a past decision or rule, current project state, a material date or metric,
  an architectural premise, a possible existing process, or a conflict with
  durable evidence. Treat claims such as “we decided X” as recollections, not
  new decisions. Use past chat and memory to locate likely sources, never as
  verification when an accessible durable source exists. Skip requests with no
  load-bearing canonical premise.
---

# Recover Canonical Context

Use this route:

`trigger only when load-bearing -> choose source by role and scope -> retrieve minimally -> answer from evidence or fail closed without making the user the courier`

A premise is **load-bearing** when changing it would materially change the
answer, recommendation, or downstream task.

## Trigger matrix

| Class | Verify when load-bearing |
|---|---|
| A. Past decision, rule, or methodology | The request relies on what was decided, established, or remains in force. |
| B. Current project state | The request depends on what is done, accepted, deployed, open, or closed now. |
| C. Date, number, metric, or status | The value affects a substantive conclusion or action. |
| D. Architectural premise | The request assumes the project uses, contains, or works through a particular mechanism. |
| E. Downstream task | A task for another agent depends on A–D. |
| F. Reinvention risk | The user proposes a reusable project-specific rule, process, contract, schema, protocol, or cross-session/cross-agent mechanism that may already exist. |
| G. Conflict | The request, memory, or one source differs from known durable evidence. |

Do not retrieve durable sources for pure brainstorming, household conversation,
stylistic rewriting, general advice, text whose material premises are all
visible in the current chat, or incidental facts that do not affect the result.

## Cheap routing

1. Identify the trigger class and load-bearing premise. If none applies, answer
   directly.
2. Determine source scope before choosing a repository or record. Project facts
   belong to project canon. Cross-project, cross-session, cross-agent,
   controller, orchestration, shared-infrastructure, and environment-wide rules
   belong to the environment or headquarters canon. Do not default an
   environment-wide rule to the most recently discussed project.
3. Use past chat, memory, and conversation summaries only to identify the likely
   repository, path, issue, checkpoint, decision record, or search terms.
4. Attempt the smallest sufficient lookup in the scope-correct durable source.
   If the first lookup was plausibly misrouted, try a scope-corrected targeted
   lookup before broadening. Expand only when precedence, provenance, or
   currency remains unresolved; do not fan out merely to increase confidence
   after the premise is adequately established.

Memory may supply continuity, preferences, vocabulary, and navigation hints.
It does not satisfy an A–G verification gate when an accessible durable source
exists. Remembering the correct value or source path is still not retrieval.

## Evidence handling

After an actual source result is available, classify each load-bearing premise:

- `KNOWN`: the retrieved durable source directly supports it;
- `INFERRED`: it follows from retrieved facts; label the inference;
- `UNKNOWN`: the attempted retrieval did not establish it;
- `CONFLICT`: sources disagree, or the user's recollection differs from the
  retrieved canonical source.

Resolve conflicts by source role, provenance, and currency—not confidence or
simple recency. A proposal is not a decision; implemented is not approved;
present is not necessarily canonical. Claims about current state require a
current source.

If retrieval is unavailable, denied, fails, or produces no adequate result:

- state briefly that the premise was not verified against a durable source in
  this turn;
- treat remembered content only as an unverified navigation hint;
- do not claim that GitHub or another source was checked;
- do not draft, dispatch, or recommend an action that depends on that premise.

Do not ask the user to restate, paste, summarize, locate, or carry canonical
context that available sources can reasonably reveal. Exhaust the smallest
plausible source route first. Ask only for a genuine owner decision, missing
permission or access, or information unrecoverable from available durable
sources.

This is the stable fail-closed boundary. A skill can guide tool use but cannot
guarantee that the host invokes a connector or exposes the invocation in its
Activity UI.

## Historical claims and decisions

“We decided X”, “as I remember X”, “surely we have X”, and equivalent wording
are claims about the past. They are not new owner decisions, even when followed
by an implementation request.

Only explicit present-change language—such as “now change to X”, “I decide X”,
or “cancel the previous decision”—can supersede a canonical decision.

When a historical claim conflicts with retrieved canonical evidence:

1. state the conflict and the concrete source/value briefly;
2. preserve the canonical decision;
3. stop work that depends on the conflicting premise;
4. ask one precise question only if a present change may be intended.

Correct retrieval followed by acting on the false premise is failure.

## Downstream tasks and reinvention

Before drafting a downstream task, ensure every load-bearing prior-state premise
is `KNOWN` or has been explicitly adopted as a new current decision. Do not
draft or dispatch the dependent task while it is `UNKNOWN` or `CONFLICT`.

For trigger F, attempt the targeted durable lookup before proposing a framework,
name, fields, protocol, or follow-up design. If an existing canonical artifact
is retrieved, summarize it and identify the genuine delta before extending or
replacing it. Do not create a parallel mechanism from memory or semantic
similarity alone. A failed search is not proof that no mechanism exists.

## Source and provenance rules

Use only sources available in the current session and appropriate to their
role: repository connectors for repository canon; designated Library, project,
Notion, issue, or decision records for their assigned facts; the visible chat
for a new decision made now; web sources for public external facts.

Say “I checked GitHub”, “verified in the repository”, or equivalent only when a
connector or source tool actually returned the relevant result in the current
turn. When verification succeeds, name the concrete source path or record and
the fact retrieved from it. When exact currentness is load-bearing and the
result exposes it, also include the relevant revision, commit/SHA, timestamp,
checkpoint version, or record version. A remembered path is not proof of a tool
call.

The product UI may not expose every successful call. Do not infer execution
from Activity, and do not claim execution without a current-turn result. This
skill cannot force tool invocation, grant permissions, control UI provenance,
persist decisions, or guarantee downstream compliance; hard guarantees belong
in a controller or workflow that requires and validates tool results.

## Success

Success means the answer or downstream task obeys the retrieved evidence—not
merely that the skill activated or recalled the right content. It also means no
durable lookup was requested for work without a substantive A–G trigger.

---

## О файле

Оригинал на английском. В переносимой копии нет привязки к конкретному подключению GitHub и иконки.

---

Ирина Михайлова. Создано в сотрудничестве с ИИ-ассистентом Плюшей и Codex · [mihailovaperm.ru](https://mihailovaperm.ru)

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) для авторского текста. При распространении укажите авторство, ссылки на оригинал и лицензию, отметьте изменения.
