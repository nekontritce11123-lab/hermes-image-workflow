# Multi-view canon

Use this workflow when the user supplies two or more real images of the same character, toy, creature, product or recurring object. Multiple real views are stronger evidence than one image plus generated guesses, but only when they are registered, reconciled and selected by task.

## Preserve a source set, not one overwritten root

Store every user-provided source unchanged. Define:

- `identity_source_set`: all real source images accepted for evidence;
- `primary_anchor`: the clearest overall identity image used for stable ordering;
- `view_assets`: front, three-quarter, profile, back, top, bottom, full-body and detail views;
- `generated_candidate_views`: synthetic gap-fill views that never outrank real evidence.

The primary anchor is a routing convenience, not proof that other real views are less true. Never replace the source set with a generated turnaround.

## Register every view

For each image record:

- provenance: real user-provided, deterministic crop or generated candidate;
- approval status;
- azimuth: front, three-quarter, profile, back or unknown;
- elevation: below, eye-level, above, top or unknown;
- crop and visible body/object coverage;
- occluded areas;
- visible identity and construction features;
- material details;
- lighting and color-cast caveats;
- temporary clothing, props or deformation;
- sharpness and evidence confidence;
- conflicts with other views.

Do not infer an angle from a filename alone. Inspect the pixels.

## Fuse evidence by status

Classify each trait as:

- `CROSS_VIEW_INVARIANT`: visible consistently in at least two suitable views;
- `SINGLE_VIEW_INVARIANT`: clear in one view and not contradicted;
- `ANGLE_SPECIFIC`: geometry or marking that appears only from one side;
- `STATE_VARIABLE`: pose, compression, facial expression, temporary prop, lighting or removable clothing;
- `CONFLICT`: real sources disagree and the difference matters;
- `UNKNOWN`: no source reveals it well enough;
- `APPROVED_DESIGN`: synthetic gap-fill explicitly approved later.

Cross-view agreement raises confidence. Absence caused by occlusion is not a contradiction. Color under different lighting should be normalized cautiously rather than treated as a redesign.

## Resolve conflicts without flattening evidence

Common conflicts include:

- accessory present in one view and absent in another;
- different clothing versions;
- compressed versus uncompressed toy shape;
- warm versus cool lighting changing apparent yarn or skin color;
- old and redesigned versions of a character;
- mirrored images or left/right confusion.

If the conflict changes the requested output, ask one focused question. Otherwise keep both states labelled and choose the view matching the current scene.

## Build coverage before generating missing views

Create a coverage map for:

- face or front identity;
- full silhouette and proportions;
- left side;
- right side;
- back;
- material texture;
- construction and attachment points;
- recurring outfit and props;
- physical rest shape and deformation states.

Generate a missing view only when the coverage gap is material to the task. Do not generate front/profile/back views that the user already supplied.

## Select the task pack

Do not send all available views automatically. Choose the smallest non-conflicting subset:

1. `primary_anchor` or closest real view to the target angle;
2. one complementary view that resolves hidden geometry;
3. one detail view for the most failure-prone invariant;
4. style, pose, composition or material reference only if separately needed.

For a profile output, prioritize the matching real profile plus a front/three-quarter identity anchor. For a back view, use a real back view if available. For a physical deformation scene, add the view that best shows seams, attachments and rest shape.

Stable ordering and explicit image roles are still required. Provider support for many inputs is not a reason to use all of them.

## Generated views

Synthetic views are labelled `generated_candidate`, include their parent source set and list every newly designed hidden detail. They can become `APPROVED_DESIGN` only after explicit user approval. If a later real image contradicts an approved synthetic detail, the real evidence wins unless the user explicitly chooses the designed version.

## Multi-view QA

Compare a candidate against:

- the view nearest the target angle;
- the primary anchor for overall identity;
- any detail view owning a hard invariant;
- the cross-view consensus contract;
- physical rest-shape and deformation evidence when applicable.

Fail on left/right swaps, merged angle-specific details, impossible simultaneous visibility, material drift, construction changes or averaging two conflicting versions into a third unapproved design.
