# Physical plausibility contract

Use this layer whenever the user asks for realism, believable contact, weight, deformation, folding, hanging, sitting, standing, carrying or interaction between objects. Visual realism fails when the scene looks photographic but the object could not physically occupy the shown state.

This is a reasoning and QA layer, not a claim that the image model runs a physics simulator.

## Describe the physical object before the pose

For every material subject record:

- major parts and their approximate mass or visual weight;
- connection type between parts;
- rigid, articulated, elastic, soft-stuffed, textile, cord-like or loose behavior;
- load-bearing parts;
- non-load-bearing decorative or flexible parts;
- center-of-mass region;
- supports supplied by the environment;
- expected gravity direction;
- contact points and collision boundaries;
- rest shape;
- allowed bending, sagging, compression, wrinkling and flattening;
- impossible states unless a visible support, wire, rig or stylized-physics exception is declared.

Do not infer a hidden armature, wire, stand, adhesive or internal skeleton merely because the desired pose would otherwise be impossible.

## Material classes

### Rigid

Wood, hard plastic, ceramic, stone and rigid metal preserve geometry under ordinary loads. They can translate or rotate, but should not squash, fold or sag without damage.

### Articulated

Hinged toys, robots and mechanical objects move at actual joints. A limb must rotate around the visible or declared joint rather than bend through a solid panel.

### Soft-stuffed

Plush and firmly stuffed crochet bodies keep a broad silhouette but compress at contact, flatten under their own weight and form soft folds around joints or seams.

### Textile or sheet-like

Cloth, clothing, blankets and soft sheets fold along gravity and contact. Unsupported areas drape; compressed areas bunch; tension creates directional creases.

### Cord-like or thread-like

String, thread, yarn tails, thin knitted limbs and ropes bend and carry tension. They normally cannot carry meaningful compression, so they buckle instead of supporting a body vertically.

### Composite

Many characters combine classes. A knitted toy may have a soft-stuffed torso, cord-like legs, rigid safety eyes and a textile accessory. Assign behavior per part, not one label to the whole object.

## Support and load-path test

Before generation, answer:

1. What carries the weight?
2. Where are the actual contact points?
3. Does the center of mass project over a support area, or is an external support visible?
4. Can each part in the load path resist the required compression, bending or tension?
5. How does the supported material deform at contact?
6. What hangs, sags, folds or trails under gravity?
7. Are parts intersecting, floating or passing through surfaces?

If these questions have no plausible answer, change the staging before generation or mark the request as stylized physics. Do not use photorealistic rendering to disguise an impossible load path.

## Knitted toy with thread legs

For a toy whose legs are literally yarn strands or narrow flexible cords:

- the legs are non-load-bearing unless an actual internal armature or support is visible or user-declared;
- unsupported standing is a hard physical failure;
- feet touching the ground do not prove support if the torso's weight cannot pass through the legs;
- a realistic state may be sitting on the stuffed body, leaning against a surface, lying down, being held, hanging, propped by a visible stand, or posed with the body itself supported;
- thread legs should bend, curve, dangle or buckle with gravity rather than remain as rigid columns;
- the stuffed body should flatten or compress where it contacts a table, hand, chair or floor;
- seams and attachment points should stay attached and carry plausible tension;
- yarn loops and stitch direction should remain visible rather than turning into smooth plastic tubes.

If the user requests the toy running, jumping or standing while also requiring ordinary real-world physics, choose a physically supported instant or ask whether a visible rig or deliberately magical physics is acceptable.

## Prompt block

```text
PHYSICAL PLAUSIBILITY - HARD REQUIREMENTS
Gravity: <direction>.
Weight support: <part or external object carrying the mass>.
Contact points: <exact contacts>.
Load-bearing parts: <parts capable of support>.
Non-load-bearing parts: <parts that must bend, hang or buckle>.
Deformation: <compression, flattening, folds, sag and seam tension>.
Collision: no floating, interpenetration or disconnected parts.
Forbidden state: <physically impossible pose or material behavior>.
```

Keep this block before mood, camera and style.

## Physical QA

Inspect the pixels for:

- plausible support and center-of-mass relationship;
- correct load-bearing versus flexible-part behavior;
- gravity-consistent sag and drape;
- contact compression and flattening;
- contact shadows and absence of visible gaps;
- joint and seam continuity;
- no floating, clipping, penetration or accidental fusion;
- no rigidification of thread, cloth or soft yarn;
- no unexplained stand, wire or support added by the model.

A beautiful image with an impossible support state is `FAIL` under a realism request.

## Escalation boundary

Text and reference images improve plausibility but do not enforce mechanics. If the same structural physical failure survives a controlled retry, return `ESCALATE`. Exact cloth state, load-bearing contact, complex deformation or multi-object collision may need a photographed pose, deterministic 3D or physics blockout, rigged asset, depth/pose controls or manual compositing.
