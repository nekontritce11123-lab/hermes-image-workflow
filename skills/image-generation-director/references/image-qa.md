# Image QA

Inspect actual output pixels after every generation. Compare the candidate only with sources that own hard requirements.

## Verdicts

- `PASS`: every hard gate passes;
- `FAIL`: at least one visible hard gate fails;
- `HOLD`: source or output evidence is too weak for a reliable verdict;
- `ESCALATE`: the task requires control not exposed by the current tool.

## Shared gates

Check:

- requested subject and exact subject count;
- requested action and setting;
- required objects, clothing, colors and materials;
- composition, crop and viewpoint when material;
- absence of extra people, parts, limbs, text, logos or objects;
- source-role discipline;
- explicit prohibitions;
- output aspect and usability.

## Style-reference gates

Do not score style as one vague feeling. Compare:

- medium and edge treatment;
- shape language and simplification;
- palette relationships and contrast;
- texture and surface rendering;
- lighting logic;
- depth and perspective;
- detail density;
- finish and imperfection level.

A style pass still fails if the candidate copied forbidden source content.

## Restyle-existing gates

Require:

- essential content retained;
- requested preservation targets retained;
- target style visibly applied;
- no unwanted identity or geometry drift;
- no style-source subject leakage.

## From-zero gates

Require:

- new requested subject, not the style reference subject;
- correct action, setting and count;
- requested composition visible;
- target style grammar visible;
- no unrequested text or symbols.

## Identity and pose gates

Load `recurring-character-director`. Identity outranks pose and style. Check defining geometry, proportions, construction, material, signature details and outfit/prop ownership.

## Atomic-edit gates

Require:

- requested change is visible;
- protected identity/content/composition remains materially unchanged;
- no broad redraw or unrelated additions;
- no accumulated drift from a failed parent.

## Physical-plausibility gates

Load `references/physical-plausibility.md`. Require:

- a plausible visible support or load path;
- center of mass consistent with that support;
- load-bearing parts capable of carrying the shown weight;
- cord-like, textile and soft parts bending, sagging or compressing appropriately;
- contact points without floating gaps;
- contact flattening, folds or seam tension where expected;
- no clipping, interpenetration, disconnected parts or unexplained hidden rig;
- no photographic rendering used to disguise an impossible state.

A knitted toy standing on thread legs is `FAIL` unless a visible or user-declared support or armature carries the weight.

## Everyday-realism gates

Require:

- plausible available light;
- ordinary spatial context;
- believable materials and contact;
- natural posture and framing;
- restrained processing;
- no studio, cinema, advertising, editorial, showroom or premium-camera spectacle.

Do not fail merely because the image is attractive. Fail when attractiveness comes from the forbidden professional-production signals.

## Controlled corrective wave

After the first parallel wave:

1. inspect every candidate before ranking;
2. name the common highest-severity failure when none pass;
3. preserve every passing contract block;
4. change only the prompt block or reference role responsible for the failure;
5. run at most one small corrective wave defined by `references/parallel-generation-scheduler.md`;
6. inspect the new pixels again.

If the corrective wave hard-fails, stop. Report the exact mismatch or route to a specialist control method. Do not keep rerolling until luck produces an acceptable image.
