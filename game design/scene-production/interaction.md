# Design the action, the prop and the other person together

## What teams report

Naughty Dog’s designers visited a climbing gym. In *Uncharted 4* the player can signal reach direction and extent. A full-body solve incorporates the root and all four limbs, expanding useful handhold spacing. Body movement gives directional feedback even if a target remains out of reach. Santa Monica described a companion who helps the player. Its later GDC overview describes independent traversal with character-specific paths. [Dornbush, Shuman and Kohari](../sources/studios.md#interaction-and-feedback)

Guerrilla gives people specific uses for objects in their settlements. Kim and colleagues adapted movement to spatial conditions in AR, including muddy surfaces. These sources motivate testing whether the actor notices an object before touching it. [Guerrilla](../sources/studios.md#world-production-and-evaluation) · [AR motion research](../sources/README.md#adapt)

## Production method to try

### Specify the exchange

Start with the player’s verb, the object’s prior state, the visible consequence and who else responds. For the level designer, draw the usable approach, stance and escape area. For animation, mark contact surfaces, local grip axes and release. For gameplay, specify the event that changes the world and what persists after cancellation.

Example proposal for passing a parcel between workers:

| Phase | Driver and visible information | Failure or interruption |
| --- | --- | --- |
| Approach | Giver owns parcel. Receiver looks at it and offers a free hand. Reserve a clear standing spot. | If occupied, wait or use an alternate spot. Keep the player’s path open. |
| Align | Receiver steps within a tested range. Both hands aim for separate local anchors on the parcel. | If the receiver turns away, relax the offer and release the reservation. |
| Contact | Giver still drives the parcel. Receiver closes fingers as the load settles. | If contact is lost before transfer, retain the original owner. |
| Transfer | A single validated event changes owner and inventory together. Preserve world transform when changing parent. | Ignore repeated events for this exchange. An interruption after transfer resumes with the receiver. |
| Recover | Giver opens fingers and unloads the shoulder, receiver adjusts balance, both leave cleanly. | Restore control, clear temporary targets and free both paths. |

The animation tells the player what occurred. Let the authoritative game state answer who has the parcel after a skip, save or retry. Test one frame before, on and one frame after transfer.

### Derive reachable space

1. Place the prop at the intended height. Sweep starting distance, left/right angle, slope and actor sizes. Keep a side view and player view. Mark where feet stay planted, shoulders remain plausible and collision permits departure.
2. If an actor cannot reach, test a step, a different approach animation or a relocated prop. Give early feedback when a candidate is blocked. Target selection needs a clear path and a stable choice when two objects compete.
3. Track a point on the palm and a point on the prop in common coordinates. In prop space, subtract the intended anchor from the observed point. Measure distance and orientation separately. Include fingertips and the other supporting hand where visible.
4. During entry inspect distance, speed, elbow direction and shoulder compression. During a hold inspect peak separation and drift across all frames. At release inspect relative velocity. For a moving deck measure sole drift in deck space.
5. Choose tolerances from camera scale and prop size. For example, at 2 pixels per centimetre a 2 cm gap spans about 4 pixels parallel to the image plane. Confirm in motion at the real angle.

### Give the companion a responsibility

Pick a benefit the player can perceive. Let the companion clear a route, steady a load or wait for an answer. Give the actor a path with their own clearance, a work spot outside the player’s lane and a fallback if the path closes. Reserve narrow spaces, release them on failure, and let story progress resume when the pair reunites.

Try approaching backwards, pausing on the threshold, repeatedly reversing, leaving mid-line and returning after a reload. Record every obstruction, duplicated hint and moment when the companion completes the player’s decision for them. Ask which action made the relationship visible.
