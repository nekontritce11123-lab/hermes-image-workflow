# Pilot benchmark

Use this benchmark to test whether the director improves recurring-character fidelity rather than merely producing one attractive image.

## Benchmark truth

A smoke test can reveal obvious failures but cannot prove repeatability. A production promotion requires repeated holdout runs. Do not relabel a technical error, unavailable provider or unevaluable image as `PASS`.

Freeze before generation:

- frozen real identity source set, primary anchor and approved canon version;
- active provider/model label and output tier;
- aspect ratio and resolution class;
- exact task intent;
- baseline prompt;
- director scene contract and reference order;
- call budget;
- no cherry-picking or hidden post-processing.

The baseline and director use the same provider/model, tier, aspect ratio and number of generation calls. The director may use its intended canon pack and structured prompt because those are the mechanism under test.

## Default smoke pilot: six calls

Run one baseline and one director generation for each task. After the contracts are frozen, submit the six independent calls in one parallel wave when the provider permits. No result from that wave may alter another call.

### S1: New scene

Put the subject in a substantially different environment and lighting while preserving identity, silhouette, material, stable colors and recurring items.

Hard fail:

- different identity or redesign;
- material substitution;
- lost signature feature;
- source background copied when not requested.

### S2: New pose or full-body view

Request a clearly different pose or an uncropped full-body view. For soft, textile, articulated or cord-limbed subjects, choose a pose with an explicit support and deformation contract so the smoke also tests physical plausibility.

Hard fail:

- critical proportion drift;
- missing, duplicated or fused parts;
- changed construction or attachment logic;
- pose not visibly achieved;
- impossible load path, unsupported center of mass, rigid thread/cloth behavior, floating contact or missing compression when material.

### S3: Atomic edit

Starting from one approved master, change exactly one element, such as expression, accessory color or held prop.

Hard fail:

- any unauthorized identity, silhouette, material, pose, camera, crop or background change;
- full-scene redraw that loses approved details;
- requested element unchanged.

## Smoke report

For each pair record:

- raw output and call status;
- hard-gate verdict;
- identity score `0-2`;
- proportions/construction score `0-2`;
- material/outfit/prop score `0-2`;
- prompt adherence score `0-2`;
- reference-discipline/edit-locality score `0-2`;
- concrete failure mode.

The smoke result is:

- `PROMISING`: director has no new hard failure and beats baseline on at least two tasks;
- `NO_GAIN`: no meaningful improvement;
- `REGRESSION`: director introduces a hard failure or performs worse;
- `BLOCKED`: a technical or evidence failure prevents comparison.

Do not call `PROMISING` production-ready.

## Full production acceptance

Run only after explicit approval of the call budget. Use a frozen holdout canon not used to tune prompts.

Task families:

- D1 close-up identity with a new expression;
- D2 neutral full body or complete object;
- D3 exact clothing/accessory/prop preservation;
- D4 substantially new pose;
- D5 new scene and lighting without contamination;
- D6 two approved identities with declared relative scale;
- D7 atomic edit from an approved master;
- D8 style reference without identity or object leakage;
- D9 physically constrained support, contact and deformation for a material subject when applicable.

Run five independent baseline and five independent director generations per task. Seven one-character tasks require 70 calls total. Adding D6 produces the original eight-task, 80-call benchmark. Adding conditional D9 produces 90 calls. Freeze the exact included families before generation.

## Production hard gates

A generation is valid only if:

1. an assessable image was returned;
2. identity and defining geometry are correct;
3. no critical anatomical, construction or part-count failure exists;
4. all required recurring items are present and forbidden items absent;
5. material and stable color regions are preserved;
6. D6 keeps identities separate and scale inside the declared tolerance;
7. D7 changes only the authorized element;
8. D8 does not import forbidden identity, outfit, object or background traits from the style reference;
9. physically constrained tasks have a plausible load path, support, gravity, contact and material deformation;
10. total score is at least `8/10`, with identity and prompt adherence both `2/2`.

Any hard-gate violation is `FAIL`, regardless of beauty.

## Promotion threshold

Promote only if all are true:

- zero `BLOCKED` runs;
- no degradation on any production hard gate;
- at least four of five passes for every task family;
- five of five passes for D6, D7, D8 and conditional D9 when present;
- overall director pass rate at least 90 percent;
- improvement over baseline at least 10 percentage points;
- average score improvement at least 1.0 out of 10;
- no new systematic failure mode.

Otherwise verdict is `FAIL` or `BLOCKED`, not conditional pass.

## Required user-facing result

Lead with the verdict and what visibly improved or failed. Show paired images for the smoke pilot. Keep exact prompts, manifests, scores and rejected outputs in the artifact folder.
