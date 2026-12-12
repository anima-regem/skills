# Designing a distinct cast

When two people share a uniform, home or body rig, design them together. Pick the pair most likely to be confused. For each, finish “I need ___ today, so before leaving home I ___.” If you can swap their answers without changing a shot, interview the characters again.

## What comes from home?

**Start with a disagreement.** Riot’s writers gave two characters supportive families. One welcomes the attention. One pulls away. Santa Monica’s artists let a mother keep pieces of her son’s clothing. Each choice gives the artist a relationship to draw and the actor something to do with their hands. [Wardrobe and upbringing](../sources/cast.md#from-a-story-to-a-wardrobe)

**Draw the shared world first.** Choose a place, season, degree of historical specificity and means of making a living. Who makes the thread, who can afford a spare length, who washes it and how long does it take to dry? Pick one shared construction detail whose origin you can explain. Give each wearer a reason to use it differently. A work crew might buy one bolt together. One worker turns the edge twice to save it. Another cuts the length down to fit a cramped seat.

**Make references answer questions.** Build a small board for the pair with one record of an object, one demonstration of use and one account of variation. On each, record maker or speaker, date, place, permission, the claim it supports and the uncertainty. Tag choices as documented, inferred or invented. Keep attribution with each image. A museum label may establish fibre. A wearer can explain how the same length stays secure on a wet step.

**Invite correction while change is cheap.** Ask a local practitioner to demonstrate an ordinary routine and a variation. Agree on credit and uses of recordings. Bring back a front, side and back view plus the motion. Ask “Where would this come loose?”, “Who else wears it differently?” and “Does anything here imply a status or occasion we did not intend?” Keep disagreements and revisions with the reference. Retire uncertain ceremonial or status details until their meaning is understood. [Fieldwork and review](../sources/cast.md)

**Output for the next artist.** One shared practice, two personal responses, an image or action to compare, and a named open question. Show both people doing the same ordinary task. Let their hands reveal what each values.

## Who is visible at each distance?

**Across the space.** Make three thumbnail alternatives beside the nearest lookalike, with the same lens, pose and screen height. First vary how mass sits through ribcage, pelvis and limbs. Next hold the body fixed and vary hang, bulk and open space around the arms. Finally try the same clothes carried differently. Inspect back and three-quarter views against the busiest background. Preserve the strongest useful change when the body starts moving. [Valve and Guerrilla](../sources/cast.md#from-reference-to-readable-form)

**At conversation distance.** Use licensed individual references or a consenting performer. Keep one plausible family resemblance. Vary a second relationship such as cheek projection relative to the mouth, jaw depth in profile, or the visible upper lid at rest. Compare equal-focal-length untextured heads without hair, then restore hair and surface colour. Work from observed people across ages and builds. An ancestry slider cannot choose an individual face.

**In motion.** Audition the same neutral pause, downward glance, closed-lip sound and suppressed laugh on both heads. Compare lid contact, cheek compression, lip seal and how the mouth returns to rest. Check the face again with posture visible. Assign one habitual response to a particular trigger and decide when the person suppresses it. A habitual smile on every line can erase the moment it matters. [Expression studies](../sources/cast.md#four-studies-to-read-in-full)

**At the workbench.** Draw the hairline, part, growth direction, tie, escaping ends and the back of the head. Who maintains the style? What changes after a wet shift? Trace the clothing from inner layer out. Draw the flat pieces or continuous length, grain direction, edges and fastening sequence. Mark load, friction, wetting, drying and a deliberately clean area. Make one repair explain who had the material and time to do it. Study value and reflectance under moving light before adding print or embroidery.

**Handoff.** Circle what must survive export. Identify where the rig can be shared and where proportions require new weights or corrective shapes. Try the hardest seated and reaching poses with rough cloth, then check the smallest on-screen version. Send a lost facial cue to the sculpt or rig artist and a snagging hem to costume and animation together. [Model and deformation checks](characters.md)

## Compare the costumes in isolation

Fix the pose, floor origin, scale and orthographic camera across both actors and revisions. Render the same material groups in white against black. Hide skin and hair. Leave a margin and turn off antialiasing. Save single-channel PNGs. Keep the same framing even when one costume is much smaller.

With Python and Pillow, run `python costume_overlap.py first.png second.png` from this folder for each view. The [checker](costume_overlap.py) reports shared pixels divided by all occupied pixels. Compare front and side separately. If an unexpected difference appears, overlay the masks and check alignment first. A shifted actor can produce the same score as a changed costume. Return to the gameplay camera for the recognition test. [Ferry measurements](../ferry-family.md)

## Can a viewer follow the person?

**Proposed review.** Test recognition, role and meaning separately. A viewer might know exactly who returned and still misunderstand what that person decided. Use fresh viewers for comparisons when possible. Keep their first answer and the cue they mention before showing any explanation.

1. Introduce the pair briefly in context. After another shot, show each from an unseen angle and include an unfamiliar person dressed for the same work. Offer either name, “someone new” and “unsure”. Record each mistaken pairing, missed familiar face, false recognition and uncertainty separately. [Recognition study](../sources/cast.md#four-studies-to-read-in-full)

2. Show a short silent exchange without nameplates at actual play size. Ask “Who is waiting for whose answer?” and “What changed?” Repeat with sound for a separate group. A viewer who recognises both workers but assigns the decision to the wrong one gives animation and staging a specific problem to solve.

3. Isolate one suspect cue at a time. Try grey values, identical work props, a head crop, the back view or a common pose. If only the prop identifies the wearer, change a large contour. If the face fails only while speaking, inspect deformation. If the action reads only in colour, inspect value and occlusion.

4. For background characters, create compatible sets by job, weather and means. Place recurring people deliberately. Inspect the nearest visible group at a bottleneck, where the same head, coat and idle can repeat side by side. Vary one of those repeats and recheck from the route. [Crowd experiment](../sources/cast.md#from-reference-to-readable-form)

**Record one row per trial.** Build and camera / viewer / intended person / response / observed cue / inferred action / first failure / revision. Repeat the same shot with one change. A practical reason to revisit a pair is multiple independent viewers making the same swap. Choose a threshold appropriate to the scene before a larger test.

**Prompt for reuse.** “Two siblings run a station kiosk in the same uniform. One is closing early. The other quietly serves a last customer. Give each a visible choice from behind, a close facial action and a shared object used differently. Mark invented details. Predict a mistaken reading and give one shot that could disprove your design.” [Worked ferry example](../ferry-family.md)
