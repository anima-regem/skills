---
name: grounded-animation
description: Use when creating or reviewing 2D or 3D animation where style identity, timing, acting, physical contact, weight, collisions, material behavior, or quality gates matter.
---

# Grounded animation

## Establish the scene and quality gate

Before authoring motion, define the intended action, output format, what must visibly change, and the **quality gate** the result must pass. Define what "good" means for this specific work: every animation has a style identity of its own and cannot be judged by one generic rubric. Snappy, stylized motion with deliberate cut frames and exaggerated silhouettes (as in *Valorant*, *Fortnite*, or *Hollow Knight*) requires different timing, poses, and transitions than weighty, committed realism (as in *Sekiro*, *God of War*, or *Black Myth: Wukong*). Anchor the gate to concrete references, key poses, and target pacing up front so the result does not drift into slow, floaty AI defaults.

For physical action, establish scene scale and time, the starting state, what supports each object, key contacts and releases, and the forces or material properties that affect the motion. Look up relevant footage or measurements when behavior is uncertain. Mark estimates and deliberate stylization.

For environmental effects, identify what causes the effect, where and when it acts, what responds, and what changes the environment in return. Use real references for the interactions that matter to the result. Check boundaries such as banks, shelter, or a waterline when they change the response.

## Source assets, discover tools, and break convention

Do not hand-build subjects the model cannot author well—for example, never assemble a human body out of boxes for limbs, a sphere for a head, and a cuboid for a torso as a finished asset. Check the project first, then search for models, rigs, props, environments, motion clips, and editable simulation setups that fit the task and can clear the quality gate. Verify usage terms, then download, import, and adapt suitable material before building from scratch. For people, start with a skinned humanoid with the required body and face controls. Add a ragdoll or muscle model when the behavior calls for it. See [asset sourcing and import](references/asset-sourcing.md) for models and clips, and [physics engines](references/physics-engines.md) for reusable effects.

When available assets do not exist or fail the quality gate, search for specialized tools, generators, capture pipelines, solvers, or helper scripts—including tools that build the tools you need—rather than forcing manual authoring through an ill-suited method. Getting a gate-passing result matters more than following conventional animation workflows: break standard keyframing conventions and use obscure, hybrid, or procedural paths when they produce better motion. See [quality gate and metacognition](references/quality-gate.md#discover-tools-and-break-convention).

For a rigged character, check joint placement, local animation tracks and skin weights separately. See [how a skeleton moves a character](references/character-skinning.md) when transferring motion, binding a mesh or diagnosing stiff fingers, twisting limbs or drifting contacts.

## Choose how motion is driven

- **Animate** deliberate performance, staging, and beats that must land on cue. Block the main poses and timing first. For characters, check silhouette, joint deformation, gaze, and any needed face controls. Label primitive stand-ins as blocking only; never pass them off as finished work.
- **Constrain** relationships that need to hold for part of the motion, such as a planted foot, a hand on a handle, or an object resting on a moving support. Check the relationship relative to the contact surface. For a moving grip, [measure the hold interval](references/asset-sourcing.md#check-a-moving-grip) and inspect the reach and release separately.
- **Simulate** motion that depends on forces, collisions, or materials interacting. Start with the project's existing tools. See [physics engines](references/physics-engines.md) when a solver is needed.
- **Combine** these methods by giving each moving part a primary driver at each beat. At a release into simulation, match the outgoing pose and linear and angular velocity so the body continues naturally.

## Enforce the quality gate and reset when needed

Make a cheap preview at the intended speed in the target view or runtime. Scrub transitions and test both sides of any relevant effect boundary. Check that contacts hold, objects react to the right causes, and motion conveys the intended style identity, weight, and timing.

Judge the rendered output honestly against the quality gate. Have the guts to call a bad animation bad and fail it—do not rationalize slow, floaty, stiff, or generic motion just because the pipeline ran cleanly. When a take fails, apply metacognition before editing: diagnose what went wrong, name the current blockers, and decide whether targeted fixes can clear the gate or whether the direction itself is wrong. If the foundation or method cannot reach the bar, discard sunk cost, return to a blank slate, and restart with a better asset, tool, or unconventional approach. State what remains unverified. See [quality gate and metacognition](references/quality-gate.md).
