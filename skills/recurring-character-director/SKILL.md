---
name: recurring-character-director
description: "Use when the same character, mascot, knitted or plush toy, creature, robot, product, or other visual identity must remain consistent across AI-generated scenes, poses, crops, edits, or multi-character compositions from one or several approved real views."
version: 1.1.1
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [image-generation, character-consistency, visual-qa, reference-images, multi-view, physical-plausibility, adaptive-canon]
    related_skills: [image-generation-director, creative-web-visual-artifacts, brainstorming, verification-before-completion]
---

# Recurring Character Director

## Overview

Build continuity outside the image model. The model does not have durable visual memory between independent calls, so every important generation must receive a small approved evidence pack plus an explicit scene contract. Higher output quality can improve rendering and prompt adherence, but it is not an identity lock.

This skill is adaptive. Human fields such as face, hair, age and clothing are not universal. A knitted toy may instead be defined by yarn, stitch pattern, stuffing, seams, limb attachment, embroidered features and head-to-body ratio. A robot, animal or product uses its own visible identity dimensions. Never force a humanoid schema onto a different object class.

Respond in the user's language. Explain the visual result and the next decision, not the internal routing machinery.

## When to Use

Use when:

- one or several approved real images must become a reusable visual identity;
- the same character, toy, mascot, creature, robot or product must survive new scenes, poses, crops or edits;
- several characters must keep separate identities and relative scale;
- a style or composition reference must not overwrite identity;
- generated views, scene masters and corrections need controlled lineage;
- the user asks to test or benchmark recurring-character consistency.

Do not use for:

- a one-off image where continuity does not matter. Use `image-generation-director`;
- exact pose, depth, geometry, typography or pixel placement that requires a deterministic compositor or a specialist pose/depth/ControlNet-class route;
- silently reconstructing unseen features as factual canon;
- automatic canon promotion without human approval;
- provider configuration changes. Changing Hermes model/provider/config is a separate approval-gated task.

## Non-Negotiable Contract

1. Preserve every user-provided real source unchanged inside an immutable `identity-source-set`.
2. Choose one `primary-anchor` for stable routing, but never let it erase or outrank contradictory real evidence from another approved view.
3. Extract only traits visible in real pixels. Mark hidden information `unknown`.
4. Treat every generated missing view as a candidate, never as recovered truth.
5. Require explicit user approval before adding a generated view or newly invented detail to canon.
6. Give every reference one primary role and state that role in the prompt.
7. Use the smallest non-conflicting task-specific subset, not every available view.
8. A rejected generation never becomes the parent of a later edit.
9. Judge actual pixels, including physical support and deformation, not tool success or prompt quality.
10. Fail closed on identity drift, character swaps, wrong proportions, physically impossible realism or non-atomic edits.
11. Never claim deterministic control that the active image provider does not expose.

## Phase 0: Capability and Privacy Preflight

Before any paid or externally processed generation:

1. Inspect the active `image_generate` tool description and current provider/model label. Do not infer the effective model from an old note.
2. Confirm that the active tool accepts `image_url` for image-to-image editing and `reference_image_urls` for additional references. If it is prompt-only, switch to a text-only fallback only with the user's knowledge; do not pretend pixels were supplied.
3. Prefer the highest verified supported image quality unless the user explicitly accepts a lower tier. If the active route is not the highest verified supported tier, stop before generation and report the exact gap. The agent cannot select a hidden backend by writing a model name into the prompt.
4. If the source is private or sensitive, state that image generation sends it to the configured provider. Proceed only when the user's request clearly authorizes using that image.
5. Freeze a bounded call budget. Ordinary production generation uses the adaptive parallel scheduler from `image-generation-director`; the default difficult-scene first wave is three independent candidates. The skill smoke pilot remains six matched baseline-versus-director calls. A repeatability benchmark requires separate approval because it is much larger.

## Phase 1: Classify the Starting State

Establish one state:

- approved character sheet exists;
- several approved real images or views exist;
- only one successful image exists;
- no visual canon exists yet.

If the user already supplied the answer, do not ask again. For one real image, preserve it as the `primary-anchor` and only member of the initial `identity-source-set`. For several real images, load `references/multi-view-canon.md`, preserve all of them unchanged, register their angles and coverage, then select the clearest overall `primary-anchor`. Do not generate views the user already supplied.

Classify the visual subject using the nearest useful class:

- humanoid;
- knitted or plush toy;
- animal or creature;
- robot, mechanical object or product;
- stylized icon, flat mascot or logo-character;
- hybrid.

The class selects candidate fields, not assumptions. Load `references/adaptive-canon-fields.md`, then retain only fields supported by visible evidence.

## Phase 2: Build the Adaptive Character Canon

Create a draft from actual pixels before generating anything. Use `vision_analyze` on every real source image, not only the primary anchor. For multi-view input, register each view, build a coverage map and separate cross-view consensus from angle-specific evidence. Classify every observation as:

- `VISIBLE_INVARIANT`: clearly visible and expected to persist;
- `VISIBLE_VARIABLE`: visible now but allowed to change by scene;
- `UNKNOWN`: hidden, ambiguous or too low-resolution to establish;
- `PROHIBITED`: traits or objects the user says must not appear.

When several real views exist, additionally record `CROSS_VIEW_INVARIANT`, `ANGLE_SPECIFIC`, `STATE_VARIABLE` and `CONFLICT`. Real cross-view agreement raises confidence; occlusion is not a contradiction. If a conflict changes the requested output, ask one focused question instead of averaging the sources into a new design.

Every invariant should be observable. Prefer `two round black safety eyes set wide apart` over `cute face`. Record uncertainty rather than resolving it with imagination.

Shared identity dimensions usually include:

- silhouette and dominant geometry;
- relative proportions and normalized scale;
- material and surface language;
- stable color blocks;
- distinctive marks, construction details or recurring objects;
- physical rest shape, part rigidity, load-bearing ability, flexibility, contact deformation and gravity behavior;
- negative constraints that prevent common redesigns.

Class-specific dimensions come from the adaptive reference. For a knitted toy, prioritize the head and muzzle shape, head-to-body ratio, limb length and attachment, yarn thickness, stitch texture, seams, stuffing profile, safety eyes or embroidery, color-block boundaries, detachable clothing and handmade asymmetry. Also classify each part physically. Thread or cord legs are flexible and non-load-bearing unless a visible or user-declared armature exists; realistic standing on them is forbidden. Record how the stuffed body compresses when sitting, how limbs sag or buckle and which surfaces can actually support the center of mass. Do not create face, hair, skin or age fields unless the pixels genuinely support them.

Start from `templates/character-canon.yaml`. The draft remains `status: draft` until the user approves it.

## Phase 3: Create Reference Assets Without Reinterpreting Real Sources

Deterministic crops may isolate only details already present in the approved real source set. Typical crops are class-dependent:

- identity anchor: face, muzzle, front panel, logo area or signature geometry;
- proportion anchor: full visible body or complete object silhouette;
- material anchor: yarn, fur, metal, paint, cloth or surface texture;
- construction anchor: seams, joints, limb attachment, embroidery or hardware;
- outfit or prop anchor: a recurring removable item.

Do not generate a crop. Cropping must preserve original pixels. If deterministic cropping is unavailable, keep the relevant real source intact and omit the crop rather than replacing it with a redraw.

Do not make redundant crops. A crop enters the pack only when it supplies clearer evidence than its parent source. Preserve every original file and record parent view, crop coordinates and provenance when available.

## Phase 4: Expand Unknown Views Carefully

Build the multi-view coverage map first. Generate only target angles or details not already covered by real sources. Handle one missing target angle at a time, but independent candidates for that same angle may run in one parallel wave through `image-generation-director`. Use the primary anchor plus the closest complementary real views as identity authority.

Each result must be labelled `candidate-view`, compared against the source set and checked for invented or changed traits. If an unseen area had no evidence, state which details were newly designed. The view becomes canonical only after explicit user approval.

Do not generate a dense turnaround sheet first. Generate separate reviewable views, approve them individually, then composite approved assets into a sheet deterministically if a sheet is useful. Do not use one unapproved candidate view as input to another candidate view.

## Phase 5: Select References by Task

Default to two to four images, not the provider maximum. More inputs are useful only when each adds non-conflicting evidence. With a multi-view canon, choose the real view closest to the target angle, one complementary view for hidden geometry and at most one failure-prone detail view before adding pose, style or composition sources.

Reference roles:

- `IDENTITY`: defining appearance and identity only;
- `BODY_OR_SILHOUETTE`: proportions, outline and construction;
- `MATERIAL`: yarn, fur, metal, paint, cloth or surface language only;
- `OUTFIT`: removable clothing only;
- `PROP`: an exact recurring object only;
- `BASE`: approved scene pixels that must be edited;
- `SCALE`: relative size lineup;
- `COMPOSITION`: positions, crop, camera and negative space;
- `STYLE`: rendering medium, palette and lighting only.

For every reference record, start from `templates/reference-manifest.yaml` and fill:

- order;
- role;
- `allowed_transfer`;
- `must_not_copy`;
- priority;
- approval status.

Use these input modes:

### New scene

Use the approved real source closest to the target angle as `image_url` when identity is the main visual authority. Add the primary anchor and only the needed complementary body, material, outfit, prop or composition evidence through `reference_image_urls`. For one-image canons, the primary anchor remains the identity source.

### Edit an approved scene

Use the approved scene master as `image_url`. Add the primary anchor or closest real view first among `reference_image_urls`, followed by only the evidence needed for the requested change. The prompt must say that the base pixels are the edit target and the real source set is the identity authority.

### Composition-sensitive scene

Use the layout scaffold as `image_url` only when composition is more important than preserving an existing scene. Add identity packs as references and explicitly forbid identity transfer between subjects. A generic reference image is not equivalent to pose/depth control.

## Phase 6: Compile a Checkable Prompt

Start from `templates/scene-contract.yaml`, then compile in this order:

1. deliverable and observable success criterion;
2. image order, source view and reference-role mapping;
3. exact subject count and subject IDs;
4. hard action, pose, position, crop and relative-scale requirements;
5. immutable identity, proportion, material and construction invariants;
6. gravity, support, load-bearing parts, contact points and allowed deformation when physical behavior matters;
7. allowed scene variables;
8. style, light, background and camera preferences;
9. explicit forbidden changes and impossible physical states;
10. review conditions.

Use requirement IDs for every hard condition, for example `ID-01`, `SCALE-01`, `PROP-01`. Keep hard constraints separate from artistic preferences.

For an edit, use exactly one semantic change:

```text
CHANGE ONLY: <one change>
PRESERVE: <identity, silhouette, material, proportions, approved outfit, camera, crop, scale and all other approved pixels>
```

Do not ask the model to change pose, clothes, environment and camera in one edit while expecting atomic preservation.

## Phase 7: Scale and Composition

Text-only size instructions are weak. Store normalized scale, for example `A = 1.00`, `B = 0.70`, and create a lineup with a common ground line when multiple subjects matter.

For each composition-sensitive scene, make a simple scaffold with subject zones, expected head and foot positions, approximate bounding boxes, depth plane and crop. Repeat the visible relationship in the prompt, such as `B reaches A's chest while both stand on the same ground and depth plane`.

This is guidance, not CAD. If exact pose, hand contact, overlap, depth or coordinates are a hard gate, return `ESCALATE` and recommend a deterministic layout or approved specialist route instead of spending more prompt retries.

For soft, knitted, textile or articulated subjects, scale and pose must also pass the physical contract from `image-generation-director/references/physical-plausibility.md`: identify what carries weight, which parts bend or sag, where contact occurs and how the material compresses. A composition scaffold cannot make a physically impossible load path realistic.

## Phase 8: Master and Lineage

After user approval, freeze the result as a scene master. Record:

- parent asset;
- exact prompt and requirement IDs;
- input images in order and roles;
- active provider/model label visible to the agent;
- aspect ratio;
- result path or URL;
- QA verdict;
- user approval status.

Every correction starts from the latest approved master plus the canonical pack. Never chain from a failed candidate. After two identity-drift failures, return to the clean master and change the route, reference set or composition method.

## Phase 9: Fail-Closed Visual QA

Use `vision_analyze` to inspect the output pixels against the canon and scene contract. Start the structured verdict from `templates/qa-verdict.json`. Compare against the real source view nearest the target angle, the primary anchor, any hard-detail view and the cross-view consensus. Do not rely on textual memory of the source set.

Hard gates:

- correct subject count and separate identity;
- defining geometry and distinctive details preserved;
- body or object proportions preserved;
- multi-view and left/right features agree with the relevant real views;
- material and construction preserved;
- load-bearing behavior, gravity, support, contact and deformation are physically plausible when realism is requested;
- outfit and recurring props correct;
- relative scale within the agreed tolerance;
- requested action and composition present;
- no transfer of identity from style or layout references;
- no unrequested redesign, extra parts, duplicated limbs, altered logo or text;
- atomic edit changed only the authorized element.

Verdicts:

- `PASS`: all hard gates pass;
- `FAIL`: one or more hard gates fail;
- `HOLD`: evidence is too weak for a reliable decision;
- `ESCALATE`: the requirement exceeds the current provider or control surface.

A beautiful identity mismatch is `FAIL`. A tool call that returned an image is not automatically a successful asset. Human approval remains mandatory for canon promotion and critical final identity assets.

## Pilot Benchmark

Load `references/pilot-benchmark.md` when the user asks to test the skill.

Default smoke pilot from one approved canon, built from one or several real views, compares baseline and director on three tasks:

1. new scene with the same identity;
2. substantially new pose or full-body view;
3. one-change edit from an approved master.

Run one baseline and one director candidate per task with the same provider/model, quality tier, aspect ratio and call budget. Total default budget: six generation calls. This smoke detects obvious regressions but does not prove repeatability.

Do not run the larger repeated benchmark without explicit approval of its call budget. Add the two-character scale test only after a second approved canon exists.

## Artifact Location

For an approved named project, follow that project's rules and keep the pack under its existing artifact/design structure. Without a named project, use:

```text
<project-root>/artifacts/character-canon/<character-id>/
```

Suggested contents:

```text
identity-sources/real/
identity-sources/generated-candidates/
canon/character-canon.yaml
references/reference-manifest.yaml
coverage/multi-view-coverage.yaml
candidates/
masters/
scenes/<scene-id>/scene-contract.yaml
scenes/<scene-id>/qa-verdict.json
```

Do not write to Obsidian unless the user asks to save the design or the project contract explicitly includes a vault artifact.

## Output to the User

Before generation, give the short canon interpretation and name any unknowns that require a design decision. After generation, show the actual image and say whether it passed, failed, is held or needs escalation. If it failed, name the failed visible invariant instead of saying only that it looks wrong.

Keep technical manifests and long QA ledgers in artifacts. Telegram gets the result, the decisive mismatch if any, and the next choice.

## Common Pitfalls

1. Treating a humanoid field list as universal. Select fields by object class and pixels.
2. Collapsing several real views into one root and losing angle-specific evidence.
3. Letting generated crops or turnaround views replace real source evidence.
4. Using all available views instead of a task-specific non-conflicting subset.
5. Putting a model name into the prompt and assuming it changes the configured backend.
6. Using a style image as an unlabeled identity source.
7. Starting an edit from the latest failed candidate.
8. Calling a scaffold deterministic geometry or physical simulation.
9. Allowing thread, cloth or soft limbs to support weight they cannot carry.
10. Promoting unseen details without user approval.
11. Reporting image-tool success as visual acceptance.
12. Running a large benchmark without an agreed call budget.

## Verification Checklist

- [ ] Starting state and object class are explicit.
- [ ] Every user-provided real source is preserved unchanged.
- [ ] One primary anchor and a registered multi-view source set exist when several views were supplied.
- [ ] View angles, coverage, occlusion, confidence and conflicts are recorded.
- [ ] Canon uses visible evidence, cross-view consensus and explicit unknowns.
- [ ] Class-specific fields are adaptive, not humanoid by default.
- [ ] Physical rest shape, support, flexibility and deformation are recorded when material.
- [ ] Every selected reference has one role, allowed transfer and forbidden transfer.
- [ ] Only the smallest task-specific view subset is sent.
- [ ] Active image provider/model capability was inspected before generation.
- [ ] Prompt hard requirements have observable IDs.
- [ ] Independent candidate generations follow the parallel scheduler; dependent canon promotion remains sequential.
- [ ] Editing starts from an approved master.
- [ ] Candidate pixels were checked against the relevant real views, scene contract and physics gates.
- [ ] Failed candidates were not promoted or delivered as passing assets.
- [ ] Generated unknown views were promoted only after explicit approval.
- [ ] Benchmark provider, tier, aspect ratio and budget are equal across variants.
