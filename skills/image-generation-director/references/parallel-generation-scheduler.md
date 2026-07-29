# Parallel generation scheduler

Use this scheduler after source roles, canon, physics and the hard prompt contract are frozen. Parallel generation reduces wall-clock latency and gives a real best-of set. It does not reduce token cost and does not repair a missing control mechanism.

## Dependency rule

Run work in parallel only when candidates are independent and use already approved inputs.

Parallel-safe:

- several fresh candidates from the same prompt and reference set;
- controlled style alternatives whose differences were declared in advance;
- baseline and candidate benchmark calls with matched budgets;
- independent QA inspections after all candidate images exist.

Must remain sequential:

- source analysis before role assignment;
- canon construction before identity-sensitive generation;
- a corrective retry that depends on a diagnosed failure;
- editing from the selected master;
- generating an unknown view and then using it as canon before user approval;
- any candidate that uses another candidate as input.

## Select a wave profile

### `FAST_SINGLE`

Use one call when the user explicitly wants the quickest draft, the task is simple and low-risk, or only one output is useful.

### `STRICT_EDIT`

Use two independent candidates in one parallel wave from the same approved base when an atomic edit or preservation-sensitive transformation is requested. Both must start from the clean base, never from each other.

### `BEST_OF_STANDARD`

Use three independent candidates in one parallel wave for:

- from-zero art;
- style transfer with meaningful stochastic variation;
- ordinary realism where materials, hands, contact or environment may fail;
- recurring identity in a materially new pose or scene;
- physically constrained soft-object scenes.

Keep hard requirements, references and roles identical. Variation may occur only in soft composition, expression, texture or lighting where the user allowed it.

### `DIVERGENT_OPTIONS`

Use three or four parallel branches only when the user asked for distinct concepts, styles or compositions. Each branch must state its one intended visual difference. Do not disguise random rerolls as meaningful options.

### `CONTROL_GAP`

Use no large batch when exact pose, load path, collision, typography, geometry or layout requires a capability the current route does not expose. At most one or two diagnostic candidates may be justified. Then escalate instead of buying more lottery tickets.

## Default selection

When the user asks for one polished final image and does not specify candidate count:

- simple textual image with low preservation risk: 2 parallel candidates;
- style transfer, everyday realism or from-zero art: 3 parallel candidates;
- recurring identity or physically constrained scene: 3 parallel candidates;
- atomic edit: 2 parallel candidates;
- explicitly fast draft: 1 candidate;
- exact-control gap: 0 to 2 diagnostic candidates, then escalation.

The director may reduce the batch when source analysis shows low ambiguity or provider limits make parallel execution unsafe. It may increase beyond four only with explicit user agreement.

## Execution

1. Freeze one hard contract, reference order, aspect ratio, provider/model tier and physics rules.
2. Choose the wave profile and total call cap.
3. Submit independent `image_generate` calls together in one parallel tool batch rather than waiting for each result before starting the next.
4. Wait until the whole wave returns.
5. Inspect every candidate against the same hard gates.
6. Rank only candidates that pass every hard gate.
7. Deliver the strongest passing result. Show alternatives when requested or when the choice is genuinely subjective.

Do not deliver the first result merely because it completed first.

## Corrective wave

If no candidate passes:

1. identify the common highest-severity failure across the wave;
2. decide whether it is prompt-correctable or a control gap;
3. preserve every block that already passed;
4. for a correctable failure, run at most one second wave of one or two independent candidates with the targeted correction;
5. for a control gap, stop and escalate without another large batch.

Default total cap is five calls for a difficult one-image deliverable: three initial candidates plus at most two corrected candidates. A benchmark has its own matched budget and must not use hidden retries or cherry-picking.

## Provider failure

If parallel calls are rate-limited or the provider rejects the batch, retry once with lower concurrency while keeping the same total budget and contract. Do not launch an unbounded sequence of retries.

## Reporting

For an ordinary request, report only the chosen image and any decisive caveat. Internally record wave size, passed/failed candidates and failure reasons when the task is durable. Never claim that three candidates prove repeatability; they only improve selection odds for that request.
