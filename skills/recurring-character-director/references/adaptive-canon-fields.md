# Adaptive canon fields

Use this reference to choose evidence fields by subject class. It is a menu, not a form that must be fully populated. Keep only traits that are visible, user-declared or explicitly approved.

## Evidence status

Every field has one status:

- `visible_invariant`: visible and expected to persist;
- `visible_variable`: visible in the approved real source set but scene-dependent;
- `unknown`: hidden, ambiguous or below useful resolution;
- `prohibited`: explicitly forbidden by the user or canon;
- `approved_design`: not recoverable from the real source set, but later designed and approved by the user.

Never silently turn `unknown` into `visible_invariant`.

## Shared dimensions

These may apply to any class:

- overall silhouette and dominant geometry;
- normalized width, height and major-part proportions;
- material and surface language;
- stable color blocks and their boundaries;
- construction logic and attachment points;
- signature marks, symbols, props or recurring items;
- intentional asymmetry;
- features that must never appear;
- evidence quality, view angle, occlusion and source provenance;
- physical rest shape, rigidity, articulation, flexibility, support, gravity behavior and contact deformation.

## Humanoid

Candidate fields:

- face outline, jaw, cheek and chin geometry;
- eye shape, spacing, iris color and eyelid form;
- nose, mouth, eyebrows and visible marks;
- hair silhouette, texture, parting and hairline;
- apparent age range and presentation supported by pixels;
- body build, shoulder/hip relationship and head-to-body ratio;
- skin tone under the observed lighting, with uncertainty noted;
- clothing construction, layers, colors and footwear;
- recurring jewelry, tools or accessories.

Avoid personality labels such as `kind`, `brave` or `mysterious` as identity geometry. They may belong to expression or scene intent.

## Knitted or plush toy

Candidate fields:

- overall handmade silhouette and stuffing profile;
- head, muzzle or face-panel geometry;
- head-to-body ratio;
- limb length, thickness, taper and attachment position;
- ear, horn, tail, wing or antenna construction;
- yarn thickness, stitch direction, stitch density and visible loops;
- plush pile, felt, embroidery or crochet texture;
- seams, joins, knots and intentional handmade asymmetry;
- safety-eye size, spacing, reflectivity and mounting;
- embroidered mouth, nose, blush, brows or markings;
- color-block shapes and exact boundaries;
- detachable versus integrated clothing or accessories;
- squishiness, firmness and edge softness inferred only from visible form;
- part-by-part physical class: soft-stuffed body, textile clothing, rigid eyes, cord-like limbs or other composite behavior;
- real load-bearing parts and parts that can only bend, hang, buckle or carry tension;
- rest shape, support state, contact flattening, sag and compression visible across supplied views;
- physically forbidden states, such as unsupported standing on thread legs without a visible or user-declared armature.

Do not add human skin, realistic hair, teeth, fingers, nails or anatomical joints unless the toy visibly has them. Do not smooth away handmade texture or replace yarn with plastic, fur or glossy fabric. Do not treat cord-like or thread limbs as rigid columns capable of supporting the stuffed body.

Useful deterministic crops often isolate the face/muzzle, stitch texture, limb join, embroidered detail, full silhouette and detachable accessory.

## Animal or creature

Candidate fields:

- species-defining skull, muzzle, ear and eye geometry;
- torso, leg, paw, hoof, claw, wing and tail proportions;
- coat, scales, feathers, skin or shell material;
- pattern boundaries, spots, stripes and color gradients;
- horn, crest, mane or whisker construction;
- posture and locomotion class;
- collar, tag, harness or recurring prop.

Do not assume a biological species when the design is intentionally hybrid. Record only the visible geometry.

## Robot, mechanical object or product

Candidate fields:

- overall dimensions and silhouette;
- panel layout, cut lines, ports and fasteners;
- wheel, joint, hinge, arm or appendage geometry;
- material finish, gloss, wear and edge treatment;
- control surfaces, screens, lights and indicator placement;
- exact brand marks or labels, with rights and text-legibility caveats;
- recurring cable, tool, mount or accessory;
- functional orientation and front/back distinction.

Exact logo text, mechanical dimensions and product geometry may require deterministic compositing or 3D references. Image generation is not a measurement tool.

## Stylized icon or flat mascot

Candidate fields:

- outer contour and negative spaces;
- flat color palette and stroke hierarchy;
- eye/mouth/icon placement;
- corner radii and geometric rhythm;
- number of limbs or graphic elements;
- outline thickness and shadow rules;
- forbidden gradients, textures or realism.

Small vector-like mascots often depend more on exact silhouette and spacing than on texture.

## Hybrid subjects

For a humanoid knitted doll, robot animal or product mascot, combine only the relevant visible fields. Pick one primary class for silhouette and construction, then add secondary-class traits. Resolve contradictions explicitly. For example, a knitted humanoid may have a face layout but its material remains yarn and its limb joins remain toy construction, not human anatomy.

## Crop-selection test

Create a crop only if all are true:

1. the crop preserves original pixels;
2. it makes one identity signal materially easier to inspect;
3. its role is not already covered clearly by another approved reference;
4. it does not hide context needed to interpret the trait;
5. its provenance can be traced to one unchanged real source image.

If these conditions fail, keep the relevant real source instead.
