# Object creation + camera micro-detail

## A. Device-power justification (mandatory before 3D/heavy work) ⏸

1. Auto-detect read-only: run this skill's `scripts/detect_device.py`
   (CPU, RAM, disk, GPU best-effort, tools present: ffmpeg/node/python/
   blender/freecad/deno/chrome). Show the result to the user; **user
   confirms or corrects** (they may also just tell you specs instead).
2. Write a short justification in `01-brief.md`/`07-render-plan.md`:
   chosen tool per scene type, render tier, and why:
   - **Low** (weak CPU/no GPU/small RAM): Three.js real-time or 2D canvas,
     720p preview renders, short frame chunks, no ray-traced Blender.
   - **Medium**: Three.js with post-processing, Blender Cycles/EEVEE at
     1080p with capped samples, Whisper `small.en` on CPU.
   - **High** (strong GPU): Blender high-sample/4K, Whisper large-turbo
     on GPU, AV1/VP9 encodes.
   - Heavy video-1 effects (150k particles, bloom, flythroughs) must be
     justified against the actual device — comments on that video flag
     load/UX/accessibility harm on weak devices.
3. Re-justify per device in distributed rendering (`rendering.md`).

## B. Object brief — ask the user before creating each object ⏸

Use this full checklist; the user may answer in free text, give reference
links, or pick autonomous (then you invent details, write them into
`object-briefs/<name>.md`, and show them in the plan for approval):

- **Shape & dimensions:** overall form, real-world size/units, proportions,
  key measurements
- **Parts:** every component, how they join/move, what is fixed vs moving
- **Materials & colours:** surface material, colours, texture, age/wear,
  transparency/reflectiveness
- **State & movement:** static or animated; what moves, how, speed,
  physics (momentum/bounce), loop or one-shot
- **Environment:** where it sits, backdrop, ground/backdrop plane, props
- **References:** links/photos/docs of the real object (from Phase 1)
- **Camera intent:** best angle to show it (feeds §C), close-up details
  that must be readable

## C. Camera micro-detail (per scene, in the scene table)

Never write generic "show object". Specify object-relative camera:

| Field | Specify |
|---|---|
| Distance | object-to-camera: extreme close-up / close-up / medium / wide, approx. framing size |
| Angle | eye-level / low / high / top-down / front / side / 3⁄4 view (degrees where it matters) |
| Lens | focal length or FOV (wide 24mm, normal 35–50mm, tele 85mm+ compression), shallow vs deep focus |
| Movement | static, push-in, pull-out, orbit, tracking alongside, crane up/down, handheld feel — start/end values |
| Framing | rule-of-thirds placement, headroom, what must stay in frame, safe-zone for 9:16 captions/UI |
| Lighting | key light direction relative to object, rim/backlight, practicals |
| Scale cues | human/reference object, ground grid, depth layers |
| Transition | cut/whip/zoom/clip-path into next scene; matches beat/SFX cue |

## D. Completeness domains (checked in QA)

Geometry/model · materials/textures · lighting · rig/animation/physics ·
camera · scale accuracy · environment/props · render settings. Missing
or unfinished domain = fix before proceeding.
