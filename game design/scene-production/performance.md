# From a recorded take to a player-controlled performance

## What teams report

Naughty Dog describes cleaning marker data before more scripting, animation and lighting work. At Guerrilla, layout combines voice, capture and environment geometry. The conversations team used automated scenes for early coverage and added timing, performance, faces and cameras. Santa Monica’s Dori Arazi describes using a doorway, actor positions, changing framing and light to redirect attention continuously. [Meyer and Arazi](../sources/studios.md#character-craft-and-performance) · [Lee](../sources/studios.md#field-research-and-design)

The rigging literature separates skeleton placement and surface attachment. A change in body proportions can break a contact that looked correct on the performer. Footplant cleanup also involves the frames immediately outside the hold. [Baran and Popović, Khronos, Gleicher and Kovar et al.](../sources/studios.md#character-craft-and-performance)

A study of noisy speech found the clearest words in an audio-driven condition. A separate VR study linked perceived animation realism with ratings of interaction quality. The tasks measure different outcomes. [Cioffi et al.](../sources/README.md#face) · [Fraser et al.](../sources/README.md#expression)

## Production method to try

### Direct an exchange

Break the script at changes of intention. For each beat note speaker, listener, tactic, what is heard, where the eyes go, what the hands are doing and what the player can interrupt. A line can end before a decision is visible. Reserve time for the listener.

Block the scene with proxy geometry at final heights. Record scratch dialogue and try a two-shot, a listener hold and the gameplay view. Choose the version that reveals the decision. Check where the player is facing before and after the camera takes control. A continuous take increases the need to plan exits, occlusion and transitions.

Use a licensed clip for common movement or rehearse with the real grip diameter and load proxy. For a new performance, agree usage with performers, record a neutral calibration, a shared sync event and reference video of both actors. Preserve take ID, body, face, audio, prop transforms, timebase, offsets and notes about missing markers. Pick the take for the exchange before polishing separate faces.

### Follow the motion through the pipeline

1. **Solve and clean.** Align reference and source time. Check marker swaps, gaps and the actor’s root path. Compare acceleration before filtering. Preserve brief finger closures, stops and gaze shifts that carry meaning.
2. **Retarget.** Align rest axes, chain endpoints, scale and bend directions. Transfer rotations onto the target proportions. Compare planted soles and palm orientation against the target set. Reposition the stance when the reach is impossible.
3. **Select movement.** For a small fixed interaction choose an authored sequence with named entry, contact, release and exit. For free locomotion inventory starts, stops, pivots and reversals. Unreal’s Pose Search queries channels against an indexed database. Try pose, velocity and future trajectory, inspect the winning clip and the runner-up at a failure, then change one weight. A missing stop needs motion coverage. [Epic, Motion Matching](../sources/studios.md#interaction-and-feedback)
4. **Blend and constrain.** Sample local joint rotations over time and blend compatible poses. Assign one owner to root travel. Apply gaze and other layers before final contact correction where they affect the arm. Ramp into the constraint and release with matching velocity. Track the hand relative to the moving prop.
5. **Deform.** In a shared model space with column vectors, a joint’s skin transform is current global joint transform times inverse bind transform. Each vertex sums the transformed bind point weighted by its joint influences. At bind, normalized weights must restore the original point. Engine palettes may include an additional mesh-space conversion. Check the visible seam while flexing one joint, then combined poses.
6. **Reimport.** Compare the authored take, exported file and cooked asset at matched times. If local curves disappear in only one version, inspect export selection, compression and detail-level bone removal before modifying the mesh.

### Diagnose a stiff hand

| Observation | Isolation test | Next change if confirmed |
| --- | --- | --- |
| Wrist moves, fingers stay curled | Plot parent-relative digit rotations through the clip. Flex a digit manually on the imported mesh. | With sound deformation and flat curves, add an authored grip or missing finger channels. |
| Fingers bend around empty space | Overlay bind joints and surface in one scale. Check top and side views. | Fit geometry and pivots, update bind data and retest a single joint. |
| Knuckles collapse only when bent | Display influences and flex one joint at a time. | Rebalance weights, then add a pose corrective for residual volume loss. |
| Grip holds, reach jumps | Plot hand speed through entry and exit with correction disabled and enabled. | Adjust the stance, approach take or blend onset at the earliest divergence. |

### Make facial acting survive playback

Start with the audio and thought changes. Set jaw travel, lip closures and rounding. Scrub closures against sound, then play at speed. Layer eye focus, lids, brows and cheek response around changes in attention. Retain asymmetry where the reference shows it. Check each speaker and silent listener on a held frame, muted playback and the final mix.

Compare two versions of one beat with the same words. Ask what was said, what the listener decided and when. If the words are clear and the decision is missed, try a longer listener hold before adding face motion. Repeat with a longer localized line, immediate skip, mid-sentence interruption and return to play.
