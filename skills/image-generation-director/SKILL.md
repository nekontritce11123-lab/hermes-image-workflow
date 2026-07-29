---
name: image-generation-director
description: "Use when a user asks to create, restyle, edit, combine, or make an AI image from text or visual references, including from-scratch art, style transfer, recurring characters, pose changes, products, physically plausible scenes, covers, parallel best-of generation, and ordinary real-life realism without a polished professional-camera look."
version: 1.3.1
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [image-generation, style-reference, image-editing, realism, physical-plausibility, parallel-generation, visual-qa]
    related_skills: [recurring-character-director, creative-web-visual-artifacts, verification-before-completion]
---

# Image Generation Director

## Overview

This is the default owner for general AI image creation. It turns a natural request plus optional images into explicit source roles, a compact visual contract, the correct image-generation mode, a bounded generation loop and pixel-based QA.

It covers four common needs without treating them as unrelated workflows:

1. restyle existing content using an attached or described style;
2. create a new artwork from zero using an attached or described style;
3. preserve a character or visual identity while changing pose, scene or crop;
4. apply a realism profile to any of the above, including ordinary lived-in reality without cinematic, commercial or professional-camera polish.

The fourth case is a cross-cutting rendering modifier, not a separate content mode. The same subject can be rendered as stylized art, polished photorealism, documentary realism or an ordinary phone-like everyday scene.

Respond in the user's language. Keep the interaction simple: infer roles when clear, ask one focused question only when ambiguity changes which pixels must be preserved.

When the same request also asks to change or prove the Hermes image provider/model tier, resolve that route first. Load `references/hermes-image-route-preflight.md`, perform the authorized switch through the official CLI, read it back, and require the first image response to report the requested tier before treating generation as valid.

A config-only request is not an image-generation request. If the user asks only to enable, switch or verify a provider/model tier, complete exactly that control action and stop. Do not start candidates, reference analysis, visual QA or the next steps quoted in a pasted handoff without a separate generation request.

When the task is to configure the current Hermes image workflow and package the proven setup for later transfer, load `references/hermes-image-workflow-packaging.md`. Configure live Hermes first, then export only verified settings, active skills, install/verify tooling and sanitized evidence. Do not broaden this into a generic CLI, MCP, ComfyUI or multi-provider platform unless the user explicitly asks for those components.

## When to Use

Use when the user says, in effect:

- make an image in this attached or described style;
- turn this image into another style;
- create a new artwork from scratch;
- keep this character but change pose, expression, clothes, crop or scene;
- combine several supplied visual references;
- make it look truly real, ordinary, candid or like life rather than a studio shoot;
- generate a cover, illustration, product visual, mascot or scene through `image_generate`.

Do not use for:

- HTML, SVG, diagrams, Excalidraw or browser mockups. Use `creative-web-visual-artifacts`;
- recurring identity work without loading `recurring-character-director`;
- exact logos, legal text, product dimensions, typography or pixel geometry that require deterministic compositing;
- searching the web for visual references unless the user asked for research or discovery;
- silently modifying Hermes image provider/model/config.

## Core Principle: Separate What Each Input Controls

Most image failures come from sending several pictures without telling the model what each one is allowed to contribute. Before generation, assign every input exactly one primary role. Load `references/source-role-routing.md` for the complete map.

Core roles:

- `CONTENT_BASE`: scene, objects and arrangement to preserve while changing appearance;
- `IDENTITY`: the person, character, toy, mascot, product or recurring object to preserve;
- `STYLE`: medium, line, shape language, palette, texture and finish only;
- `POSE`: body geometry or action only, never identity or clothing;
- `COMPOSITION`: camera, crop, placement, negative space and hierarchy only;
- `MATERIAL`: yarn, fur, metal, paint, cloth, glass or another surface only;
- `PALETTE`: color relationships only;
- `OUTFIT_OR_PROP`: a specific recurring garment or object only;
- `BASE_EDIT`: approved pixels that must be edited rather than redrawn.

For each input specify `allowed_transfer` and `must_not_copy`. A style image must not silently donate its face, subject, clothing, text, logo or background. A pose image must not replace the target identity.

## Fast Intent Router

Choose the narrowest mode that matches the request.

### Mode A: RESTYLE_EXISTING

Use when an existing image supplies the content and another image or text supplies the target style.

- `image_url`: the content/base image to transform;
- `reference_image_urls`: style, palette or material references;
- preserve: subject identity when requested, object count, pose, composition and essential content;
- change: visual medium, line, palette, texture, lighting and finish.

If the user says only `сделай эту картинку в таком стиле` and supplies two images, identify which is content and which is style. Ask only if their roles are genuinely unclear.

### Mode B: CREATE_FROM_ZERO

Use when the target scene or artwork does not yet exist.

- no content base is required;
- use text for subject, action and composition;
- pass attached style images through `reference_image_urls` with role `STYLE`;
- keep semantic content and style grammar in separate prompt blocks.

A style reference is not a request to copy the depicted subject. Extract its visual grammar, then apply that grammar to the user's new content.

### Mode C: PRESERVE_IDENTITY

Use when the same person, character, knitted toy, creature, robot, product or mascot must survive a new pose, view, scene or edit.

Load `recurring-character-director` and follow its adaptive canon, reference pack, master-lineage and fail-closed identity QA. This general skill owns initial routing and final rendering mode; the recurring skill owns identity continuity.

### Mode D: EDIT_BASE

Use when one approved image should change in one specific way.

- `image_url`: approved base/master;
- add only references needed for the one change;
- compile `CHANGE ONLY` and `PRESERVE` blocks;
- reject a broad redraw when the task requested an atomic edit.

### Mode E: MULTI_SOURCE_COMPOSITION

Use when identity, pose, outfit, composition and style come from different images.

Label every source by number and role. Prefer the smallest set that covers the task. If two sources both claim authority over the same feature, resolve that conflict before generation.

## Realism Is a Modifier

Choose one rendering profile after choosing the content mode:

- `STYLIZED_ART`: illustration, animation, painting, graphic or craft language;
- `POLISHED_PHOTOREAL`: intentional professional photography or premium commercial realism;
- `DOCUMENTARY_NATURAL`: believable unstaged observation with competent but restrained capture;
- `EVERYDAY_LIVED_IN`: ordinary real life, casual framing and available light without the look of a campaign, cinema frame or professional shoot.

When the user asks for ordinary lived-in realism, including phrases such as `как в жизни`, `обычный реализм`, `без эффекта проф камеры`, `не киношно` or `как будто реально сфоткали`, default to `EVERYDAY_LIVED_IN`. Load `references/everyday-realism.md`.

Do not confuse realism with maximum polish. More dramatic light, shallower depth of field, cleaner surfaces and stronger color grading often make an image less believable as ordinary life.

## Physical Plausibility Is a Hard Layer

Photographic appearance is not enough. When weight, support, contact, folding, compression, hanging, deformation or collision matters, load `references/physical-plausibility.md` and build a physical contract before the artistic prompt.

Classify each relevant part as rigid, articulated, soft-stuffed, textile, cord-like or composite. Record which parts bear weight, which bend or sag, what supports the center of mass, where contact occurs and how material deforms there. A knitted toy with thread legs cannot realistically stand on those legs unless a visible or user-declared armature, rig or support carries the body.

Under a realism profile, impossible support, floating contact, rigid thread, missing compression or gravity-defying folds are hard failures. If the user wants intentionally magical or cartoon physics, mark that exception explicitly instead of calling it real-world realism.

## Step 1: Interpret the Request

Extract six axes:

1. **Content source**: existing image, textual subject or both;
2. **Style source**: reference image, textual style or none;
3. **Preservation target**: identity, content, pose, composition, material, text or nothing;
4. **Allowed change**: style, pose, scene, outfit, object, light, camera or complete creation;
5. **Rendering profile**: stylized, polished photo, documentary or everyday lived-in;
6. **Physical behavior**: support, load-bearing parts, flexibility, contact and deformation when material.

If these axes are clear, act without a questionnaire. Ask one focused question only when the ambiguity changes the image roles. Examples:

- one attached image plus `сделай так же`, with no subject or edit target;
- two attached images without any indication which is content and which is style;
- `оставь всё тем же`, when the requested change conflicts with preservation;
- a recurring character request where no approved identity source is identifiable.

Before a multi-reference call, summarize roles in one short sentence, for example: `Фото 1 сохраняет персонажа, фото 2 задаёт только позу, фото 3 только стиль`.

## Step 2: Analyze Visual References

Use `vision_analyze` on every material source. Do not rely on filenames, captions or memory of a previous image.

For a style reference extract observable grammar:

- medium and rendering process;
- line quality and edge treatment;
- shape language and degree of simplification;
- palette relationships and contrast;
- texture and material treatment;
- lighting logic;
- depth and perspective;
- composition rhythm and negative space;
- detail density;
- finish, imperfections and prohibited leakage.

For content or identity references, extract only the evidence required by the task. Do not overload the prompt with every visible object.

When a named artist or brand style is sensitive or over-specific, translate it into observable visual traits and produce an original result rather than copying signature subject matter, marks or text.

## Step 3: Build a Compact Image Contract

Start from `templates/image-request.yaml` for durable/project work. For a one-off request, keep the same fields in working context without creating unnecessary files.

Compile these blocks:

1. `GOAL`: the intended image and success criterion;
2. `SOURCE ROLES`: image order, role, allowed transfer and forbidden transfer;
3. `CONTENT`: who or what is shown, action, setting and subject count;
4. `PRESERVE`: identity, content, geometry, material, composition or approved base pixels;
5. `CHANGE`: the exact requested transformation;
6. `STYLE`: observable style grammar, not vague adjectives alone;
7. `REALISM PROFILE`: only when realism is requested;
8. `PHYSICAL PLAUSIBILITY`: gravity, support, load-bearing parts, contacts, deformation and impossible states when material;
9. `COMPOSITION`: crop, viewpoint, hierarchy, subject zones and negative space;
10. `PROHIBITED`: leakage, redesign, impossible mechanics, extra subjects, unwanted text, camera polish or other failure modes;
11. `OUTPUT`: aspect ratio and any delivery constraint;
12. `QA`: observable hard gates.

Hard requirements come before mood and atmosphere. Do not bury preservation constraints inside a long artistic paragraph.

## Step 4: Capability and Quality Preflight

Before generation:

1. inspect the active `image_generate` tool description and effective provider/model label visible in the current turn;
2. verify whether the task needs `image_url` and `reference_image_urls`, and confirm the active tool exposes them;
3. if exact pixel dimensions matter, inspect the saved image itself after generation. Treat tool `size` metadata as the requested backend size, not proof of the actual PNG dimensions;
4. never put a model name into the prompt expecting it to change the configured route;
5. Prefer the highest verified supported quality unless the user explicitly accepts a faster or cheaper tier. If a higher verified route exists but the active route is lower, stop before generation and state the exact blocker. When the user authorizes a switch, load `references/hermes-image-route-preflight.md`, use the official `hermes config set` path, read back the setting and verify the model reported by the first image response. Do not manually overwrite protected config or attempt browser-console mutation.
6. if private images will be sent to the configured provider, proceed only when the image-generation request clearly authorizes that use;
7. freeze the candidate budget.

Freeze the candidate budget and wave profile by loading `references/parallel-generation-scheduler.md`. Independent candidate calls should run together after the hard contract is frozen. Default behavior is adaptive: one explicitly fast draft, two strict atomic-edit candidates, or three parallel candidates for style transfer, from-zero art, recurring identity, everyday realism and physically constrained scenes. Stop after the first passing wave; if all fail for one correctable reason, allow one small corrective wave. Do not run a large batch across a known control gap.

## Step 5: Call the Image Tool Correctly

### Existing content or base edit

Pass the actual base pixels through `image_url`. Put style, identity, pose, material and composition sources in `reference_image_urls` in the same order declared in the prompt.

### From zero with visual style

Omit `image_url` unless a base canvas is truly required. Pass style references through `reference_image_urls` and state that they control visual grammar only.

### From zero with textual style

Use a text prompt plus the requested aspect ratio. Do not invent a reference image or browse for one unless asked.

### Recurring identity or pose change

Follow `recurring-character-director`. Identity source set, primary anchor and approved masters outrank style and pose references. When several real views exist, select the real view closest to the target angle plus only the complementary evidence needed for hidden geometry.

### Parallel candidate wave

After source analysis, reference selection, physical staging and the hard contract are frozen, submit independent candidate calls in one parallel tool batch according to `references/parallel-generation-scheduler.md`. Every candidate in a best-of wave uses the same hard requirements, provider/model tier, reference order and aspect ratio. Do not start dependent edits or canon expansion in the same wave.

### Aspect ratio

Use the ratio implied by the destination when clear. Otherwise infer from composition: portrait for a standing full-body subject or vertical poster, landscape for a broad scene, square for a balanced single-subject asset. Ask only when crop sensitivity makes the choice material.

## Step 6: Pixel-Based Visual QA

Tool success is not visual success. Load `references/image-qa.md`, inspect the generated pixels with `vision_analyze`, and compare them with every source that owns a hard requirement.

Evaluate separately:

- content accuracy;
- identity preservation when applicable;
- style grammar match;
- source-role discipline and leakage;
- pose and composition;
- material and surface fidelity;
- physical support, gravity, contact, load-bearing behavior and deformation;
- realism profile;
- explicit prompt requirements;
- unwanted text, logos, duplicated parts or extra subjects;
- atomic edit locality.

Use `PASS`, `FAIL`, `HOLD` or `ESCALATE`.

Evaluate the complete parallel wave before selecting a result. Rank only candidates that pass every hard gate. If all candidates share one concrete correctable failure, make one targeted corrective wave as defined by the scheduler. If the failure is structural or survives that wave, stop and report the mismatch or capability gap.

Do not send a failed candidate as if it passed. It may be shown only as clearly labelled diagnostic evidence or when the user explicitly asks to compare attempts.

## Mode-Specific Acceptance

### RESTYLE_EXISTING

Pass only if essential content and requested preservation targets remain, while the target visual grammar changes. Fail if the style reference donates its subject, face, clothing, text, logo or background without permission.

### CREATE_FROM_ZERO

Pass only if the requested subject, action, count, composition and style are all visible. A beautiful but semantically wrong artwork fails.

### PRESERVE_IDENTITY

Use the hard gates from `recurring-character-director`. A changed identity, body/object proportion, construction or signature feature fails even when style match is strong.

### EDIT_BASE

Pass only if the authorized change is visible and protected content remains materially unchanged.

### EVERYDAY_LIVED_IN

Pass only if the image reads as plausible ordinary observation rather than a film still, advertisement, fashion editorial, showroom render or professional portrait. Do not force ugly blur, extreme noise or accidental distortion merely to look casual. Weight, support, gravity, contact and material deformation must also remain physically plausible; photographic surface quality does not excuse an impossible pose.

## Delivery

For every generated or edited image delivered through Telegram, preserve the original local artifact bytes:

- include `[[as_document]]` in the same final response as `MEDIA:/absolute/path/to/original.png` (or the actual original extension), so Hermes routes the image through Telegram `sendDocument` instead of recompressing it through `sendPhoto`;
- use the original local output path returned by `image_generate`. Never download the Telegram preview/photo and feed that JPEG round-trip back through `image_url`;
- default to the uncompressed document only. Send an additional inline photo preview only when the user explicitly asks for one, because the preview is a compressed derivative and duplicate delivery adds noise;
- when format or quality matters, inspect the original local artifact before delivery and report its actual format and dimensions. A Telegram-received `.jpg` is not evidence that the original output was JPEG;
- never chain an edited Telegram derivative into another edit. Keep the immutable original references and original generated artifact as the source lineage.

For a simple one-off request, return the actual generated image as the uncompressed document and one short sentence. Do not dump the full prompt or QA ledger unless asked.

For project or recurring work, preserve the request contract, exact source roles, prompt, original local output and QA verdict under the owning project's artifact structure. Without a named project, use:

```text
<project-root>/artifacts/image-generation/<request-id>/
```

Do not create an Obsidian note automatically. Do not post, publish, upload to an external account or change provider configuration without separate authorization.

## Common Pitfalls

1. Treating every attached image as an undifferentiated reference.
2. Using a style image as the edit base when its content should not survive.
3. Letting pose references overwrite identity or outfit.
4. Generating from zero when the user asked to edit existing pixels.
5. Calling cinematic advertising imagery `real life`.
6. Adding heavy noise, blur or bad anatomy to simulate candid realism.
7. Rendering a physically impossible state with photographic surfaces and calling it realistic.
8. Treating cord-like or thread limbs as rigid load-bearing columns.
9. Inventing a hidden stand, wire or armature to rescue an impossible pose.
10. Writing a long mood paragraph before hard preservation and physics rules.
11. Using more references than needed.
12. Claiming a higher model tier than the active tool actually exposes.
13. Mutating protected Hermes config manually instead of using the official CLI.
14. Treating config readback as runtime proof without checking the model reported by `image_generate`.
15. Spending lower-tier calls after the user required a fail-closed High route.
16. Running independent candidates sequentially and wasting wall-clock time.
17. Running a large parallel lottery when the actual blocker is missing pose, depth, mask or physics control.
18. Reporting a returned image as accepted without inspecting its pixels.
19. Expanding a direct image request into unsolicited concepts or a visual research project.
20. Starting paid or quota-consuming generation after a config-only tier switch request.
21. Expanding a practical Hermes setup into a generic CLI, MCP, ComfyUI or multi-provider platform without explicit scope.

## Verification Checklist

- [ ] Content mode and rendering profile are explicit.
- [ ] Every input image has one primary role.
- [ ] `allowed_transfer` and `must_not_copy` are explicit for multi-source work.
- [ ] Existing base pixels are passed through `image_url` when editing.
- [ ] Style references control style, not identity or content.
- [ ] Recurring identity work loaded `recurring-character-director`.
- [ ] Everyday realism excludes cinematic and professional-camera leakage.
- [ ] Physical support, load path, gravity, contact and deformation are explicit when material.
- [ ] Flexible or cord-like parts are not treated as load-bearing without evidence.
- [ ] Active provider/model capability and quality route were inspected.
- [ ] Any authorized tier change used the official Hermes CLI and was read back.
- [ ] The first generated image response reported the requested tier before candidates were accepted.
- [ ] Wave profile and total candidate budget are bounded.
- [ ] Independent candidates were launched in parallel after dependencies were resolved.
- [ ] Actual pixels were checked against content, style, preservation and physics gates.
- [ ] Telegram delivery uses `[[as_document]]` with the original local artifact path; no Telegram-round-trip JPEG is used as a future source.
- [ ] Failed outputs were not presented as successful.
