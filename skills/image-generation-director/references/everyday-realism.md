# Everyday lived-in realism

Use this profile when the user wants an image to look like ordinary reality rather than professional photography, a film still, an advertisement or a polished 3D render.

## Target impression

The viewer should feel that a real person could have seen and casually photographed this moment. The image may still be clear and aesthetically usable, but it should not look staged, retouched or optimized by a commercial crew.

## Positive visual contract

Prefer:

- plausible ordinary environment with small signs of use;
- available daylight, room light or mixed practical lighting;
- normal exposure with restrained highlights and shadows;
- eye-level, chest-level or plausible phone-held viewpoint;
- moderate depth of field, with context still readable;
- natural posture, spacing and facial tension;
- ordinary fabrics, skin, yarn, plastic, wood, metal and wall textures;
- small asymmetries and realistic wear where appropriate;
- slightly imperfect but intentional-enough framing;
- believable scale, contact shadows and object placement;
- restrained color response without cinematic grading;
- subtle sensor or compression character only when it improves plausibility.

## Exclude professional-camera leakage

Usually forbid:

- studio key, fill and rim lighting;
- dramatic spotlighting or perfect golden-hour staging;
- fashion-editorial posing;
- commercial product-shot cleanliness;
- extreme shallow depth of field or large artificial bokeh;
- anamorphic flare, cinematic haze or teal-orange grade;
- glossy skin retouching, pore removal or beauty smoothing;
- exaggerated HDR, hyper-clarity or razor-sharp microcontrast;
- pristine showroom surfaces and perfectly arranged clutter;
- impossible dynamic range;
- film-still composition that makes every object look intentionally placed;
- visible camera-brand simulation as a substitute for realism.

## Do not overcorrect

Ordinary realism does not mean an ugly or broken image. Avoid:

- excessive motion blur;
- severe digital noise;
- crooked horizon without scene reason;
- crushed exposure;
- smeared faces or malformed hands;
- random lens distortion;
- fake date stamps or interface overlays unless requested;
- making every surface dirty;
- low resolution merely to appear authentic.

## Prompt block

```text
REALISM PROFILE - EVERYDAY_LIVED_IN
Render as a believable ordinary moment observed in real life, not as a film still,
advertisement, fashion editorial, studio portrait or premium product shoot.
Use plausible available light, restrained color, readable environmental context,
natural posture, real material texture and mildly imperfect everyday framing.
No studio lighting, cinematic grading, artificial bokeh, glossy retouching,
showroom cleanliness, dramatic lens effects or professional-camera spectacle.
```

Adapt the block to the subject. A knitted toy in a home should retain visible yarn and normal room light. A person should retain natural skin and posture. A product should appear in a plausible lived environment rather than on an immaculate commercial set.

Everyday realism also requires ordinary mechanics. Load `references/physical-plausibility.md` whenever weight, support, contact, folding or deformation matters. A natural phone-like image still fails if a soft object floats, thread legs carry impossible weight, cloth stays rigid or contact produces no compression.

## Acceptance questions

- Could this scene plausibly exist without a production crew?
- Does the lighting have a believable source?
- Are context and materials more convincing than dramatic?
- Is the image clear without looking commercially perfected?
- Did the model add cinematic or studio signals despite the prohibition?

If the answer to the last question is yes, the realism profile fails even when the image is attractive.
