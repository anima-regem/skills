# From a person’s work to a game-ready character

When characters share a base mesh, occupation or community, start with [cast design](cast.md) to decide what each person would choose to wear and which features must survive production.

## What teams report

The *Mirage* team had cultural and language advisers create a working vocabulary and record pronunciations. Sucker Punch compared museum objects, books and films while confronting gaps in period architecture. Guerrilla’s writers start with desires, obstacles and what a character leaves unsaid. In *God of War Ragnarök*, fabric passed down from parents sits alongside the younger character’s own handiwork. [Maguid, Chiew, Lee and Orlady](../sources/studios.md#field-research-and-design)

Alena Dubrovina describes a negotiation at Larian. Writers and designers identify the role, technical animation sets constraints, concept artists explore, then the modeler takes an early shape back into the game. Cinematic dialogue helped motivate a head scan pipeline. Hair also required changes to shading and the team’s skills. Coutinho’s individual project shows a complementary technique for deriving a deformable runtime mesh from a detailed sculpt. [Dubrovina, Coutinho and Epic](../sources/studios.md#character-craft-and-performance)

Changing clothes alone affected how viewers rated personality in Cheng and Wang’s experiments. Their variables included neckline, waist and sleeve design. Which combinations read as familiar, wealthy or competent in another place remains a question for its audience. [Outfit study](../sources/README.md#outfit)

## Production method to try

### Research one consequential habit

Ask “What does this person do when interrupted in the middle of work?” That question hands animation a transition, design an interruptible action and art a prop with history.

1. **Gather different evidence for different questions.** Use dated collections for construction, records or testimony for social practice, and consented observation for timing. For a living practice ask a practitioner to demonstrate a normal cycle, a common mistake and recovery. Capture effort, sequencing and what the other hand does. Ask how the routine varies by person.
2. **Log the boundaries.** For each item record creator, place, date, context, stable source, usage rights, directly visible fact, uncertainty and planned use. A photograph of a repaired seam supports its appearance. Who repaired it and why needs independent evidence or a fiction label.
3. **Review before lock.** Bring a regional adviser the annotated design, contested details, alternatives and spoken names. Record advice, pronunciation samples with agreed usage, unresolved disagreements and which version entered the script. Review a performed line again after localization.
4. **Write a character brief.** Give the actor an immediate objective, a competing obligation, a public tactic and a private tell. Give art one worn surface, one maintained surface and their causes. Give design the player action that forces a choice.

### Choose a design at the viewing distance

Draw several small silhouettes in the same working pose. Change the distribution of mass, exposed hands, carried load and negative space. Put candidates beside the rest of the cast against the actual background. Reduce them to their on-screen height. Can someone locate the hand exchange and distinguish the two workers from behind?

Develop the selected silhouette into front, back, side, grasp and seated views. Mark layer order, attachment points, open seams, moving cloth and how a person gets dressed. For each close-up detail give the story reason and the shot where it will register. Remove one suspected cue and repeat the reading test. Ask what the person just did before revealing the design intent.

### Build a deformation sample before the whole cast

| Stage | Practical work | Reject or revise when |
| --- | --- | --- |
| Source and scale | Try an existing rigged base. Check commercial, modification, source redistribution and likeness rights separately. Import with a known length and compare reach, hand span, head and eye height with the scene. | A conversion silently changes units or the license excludes the planned delivery. |
| Form | Block large skeletal landmarks and facial planes. Use a scan as a reference for volumes. Align jaw hinge, eyeballs, lids, lip seal and teeth before adding pores. | A three-quarter blink leaves a gap or the speaking jaw exposes the mouth interior incorrectly. |
| Runtime mesh | Trace deformation loops around eyes, mouth, shoulder, thumb and knuckles. Spend geometry on silhouettes and folds that change shape. Keep vertex order stable through facial shape exports. | A fist collapses the thumb web or the same smile pulls differently after export. |
| UVs and baking | Unwrap, compare texel density at final framing, pad islands for lower mip levels and bake high-resolution surface normals onto the triangulated runtime mesh. Match tangent basis on export and import. | A moving light exposes seam flips or projection from a nearby garment. Separate intersecting parts during the bake. |
| Skin and eyes | Check clean base colour, roughness, normals and scattering in neutral light first. Rotate a broad light across lids and cheek, then try side and back light. Check the gaze under a moving camera. | Highlights obscure the iris, or lighting appears fixed to a painted face. |
| Hair and clothing | Start with the largest hair clumps. Check parting, roots, silhouette and transparency in motion. Anchor cloth at the body, weight the fitted sections, then simulate loose edges with simple collision where visible. | A collar floats on a turn, a strand shimmers at distance or a hanging end crosses a working hand. |
| Distance and handoff | Export close, play and distant representations as needed. Record material slots, texture memory, skeleton revision, facial controls, collisions and override costs. | A switch changes identity, loses a required joint or breaks contact. |

**First review.** Record the character walking into light, looking down, touching a prop, listening and interrupting the action. Compare neutral and final lighting. A static turntable can conceal a broken shoulder or a face that stays still when listening. Send failures to [performance](performance.md) with the pose, camera and affected mesh.
