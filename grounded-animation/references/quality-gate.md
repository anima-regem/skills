# Quality gate and metacognition

An animation succeeds only when the rendered motion passes the quality gate for its chosen style identity. A clean script run, zero import errors, or a passing contact trace does not make a bad animation good.

## Define style identity and the quality gate

Every good animation has an identity of its own. Two animations in different languages cannot be judged on one generic scale. Define the expected style and pass/fail gate with the user before authoring—do not settle for a vague request for "good animation."

| Style language | Reference examples | What defines quality | Common AI failure mode |
| --- | --- | --- | --- |
| Snappy, stylized readability | *Valorant*, *Fortnite*, *Hollow Knight* | Crisp anticipation, deliberate cut frames or stepped holds, exaggerated silhouettes, clear impact frames, fast recovery | Uniform spline easing that turns snappy beats into slow, mushy drift |
| Weighty, committed realism | *Sekiro*, *God of War*, *Black Myth: Wukong* | Mass and momentum through hips and spine, grounded foot plants, follow-through, credible recovery from heavy impacts | Weightless sliding, linear limb swings, zero torso commitment |
| Subtle acting and close-ups | Dialogue scenes, character studies | Intentional gaze, breathing, finger and hand articulation, believable facial transitions | Frozen hands, lifeless eyes, robotic head nods |
| Physical and environmental response | Water, cloth, debris, props | Clear cause-and-effect, boundary reactions, coherent scale and velocity | Slow-motion floatiness, props ignoring forces or clipping boundaries |

Before building, write down the concrete gate for this shot or gameplay action:

- **Style identity and references:** which game, clip, or frame language defines the look, and what must stay distinct from other styles.
- **Timing and pacing:** target duration, snappy vs. heavy tempo, and any required cut frames, hit-stops, or held poses. Explicitly guard against slow, floaty default timing.
- **Key poses and silhouettes:** the frames that must read unmistakably on their own.
- **Physical and contact bar:** required foot plants, grips, follow-through, and deformation limits.
- **Automatic fail triggers:** defects that immediately fail the take (primitive stand-in geometry, sliding contacts, stiff extremities, missed style tempo).

## Discover tools and break convention

Do not try to hand-author geometry or motion the model cannot produce at gate quality. In particular, never build a human body out of primitive boxes for limbs, a sphere for a head, and a cuboid for a torso as a finished deliverable. Primitives are valid only as explicitly labeled blocking while sourcing or building the real asset.

Escalate in order until the output can clear the quality gate:

1. **Search for existing assets first.** Look for rigged models, motion clips, editable simulations, and packs that already meet the target style and quality bar. See [asset sourcing and import](asset-sourcing.md).
2. **Discover tools that create what is missing.** When existing assets do not exist or fail the gate, search for specialized tools, generators, parametric builders, auto-riggers, pose/mocap extractors, solvers, addons, or CLI pipelines that can produce the asset or motion—including writing or combining helper tools that build the tools you need.
3. **Break conventional animation methods to get the result.** Getting a gate-passing animation matters more than following textbook manual keyframing. When standard workflows stall or produce stiff results, look for unconventional or obscure paths:
   - Extract poses or motion from reference footage and retarget them instead of hand-keying from scratch.
   - Drive motion with physics, ragdolls, or procedural constraints, then bake, retime, and trim the result.
   - Use deliberate cut frames, stepped holds, pose-to-pose swaps, or smear/morph tricks instead of forcing smooth spline interpolation everywhere.
   - Combine 2D, shader, vertex-cache, or niche open-source CLI tools when they deliver cleaner motion than manual rig posing.

## Call a bad animation bad

Review the rendered preview at real playback speed and frame-by-frame on transitions. Judge it against the defined quality gate with complete honesty.

- **Have the guts to fail it.** If the animation is bad, say plainly that it is bad and does not pass the quality gate. Do not soften a failed take into "looks good overall, just needs minor polish."
- **Watch for typical AI slop tells:** slow or uniform-speed motion, floaty weightless limbs, primitive or broken geometry pretending to be a character, generic spline blends that erase style identity, frozen fingers/faces, or weak silhouettes on key frames.
- **Cite exact evidence:** name the failing frames, beats, or contacts and which gate criterion they violate.

## Metacognition: diagnose, mitigate, or reset to a blank slate

When an animation fails the quality gate, stop and reason about *why* before editing keyframes.

1. **Diagnose what went wrong.** Separate surface symptoms (looks slow, silhouette is muddled, hand misses prop) from the root cause (wrong timing curve, inadequate rig/mesh, wrong production method, or mismatched style language).
2. **Audit current constraints.** Ask what is actually blocking quality right now: the asset, the rig controls, the solver, the authoring method, or your own assumptions.
3. **Choose between local mitigation and a blank-slate reset:**
   - **Mitigate locally** when the asset, rig, and style direction are sound and targeted changes will clear the gate—for example, tightening timing, cutting frames, sharpening key poses, swapping a motion clip, or fixing a constraint or skin weight.
   - **Reset to a blank slate** when the direction itself is wrong. Discard sunk cost and start fresh with a different asset, tool, or unconventional pipeline when:
     - Two consecutive fix passes still fail the same gate criterion.
     - The mesh or rig cannot express the required poses, silhouettes, or deformations.
     - The motion's tempo or visual language is fundamentally wrong for the target style.
     - You are hand-tweaking dozens of curves to fake what a sourced clip, solver, or specialized tool would produce cleanly.

When resetting, state clearly why the previous direction failed, drop the broken setup instead of carrying over bad curves or primitive stand-ins, and rebuild from the new foundation against the same quality gate.
