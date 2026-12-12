# The Last Crossing · the ferry family

## Where father and son look alike

The UE 5.5.4 lesson gives the player two men who work on the same boat. How much distinction is the clothing doing before hair, colour, pose and dialogue help? [Story and lesson](last-crossing.md)

![Front costume masks for Dhruva, Ketu and Ila. The father and son share almost the entire outline. Their side overlay differs mainly at the chest.](costume-comparison.png)

**Observed.** Of 15,553 distinct costume vertex positions on each man, 12,646 coincide exactly. The shared lower shape and diagonal across the chest leave little distinction head-on. Ila’s longer, wider lower outline is easier to separate in this comparison. The same MakeHuman base blend feeds all three faces with age and sex variations. Each has the same four expression controls. The comparison measures geometry alone. Player recognition remains untested.

**Method.** Import the three Family FBXs into a fresh Blender 4.3.2 scene each, animations off. Use world coordinates before actor scaling. Select triangles assigned to Costume, including accessories. Project X/Z for front and Y/Z for side. On a 1,000 by 1,950 pixel canvas, use 1,000 pixels per metre, origin at (500, 1910), up negative. Round vertices to the nearest pixel and fill triangles into binary masks. Divide shared pixels by the union. Front gives 390,230 / 391,573 and side gives 242,187 / 253,708. The source FBX SHA-256 prefixes are 877d944496c4 for Dhruva, 5df864781775 for Ketu and 2d3d997e34fd for Ila. The figure uses project costume geometry only.

## Second fitting in the six-scene Unreal build

Dhruva now wears a fold across both shoulders and Ketu ties his cloth at the waist. Repeating the projection above on the new FBXs (SHA-256 prefixes `5887f55fa236` and `a91baed6e20e`, respectively) gave these [mask comparisons](scene-production/cast.md#compare-the-costumes-in-isolation).

| Costume view | Lesson | Six-scene build |
| --- | ---: | ---: |
| Front | 99.66% | 325,138 / 431,078 = 75.42% |
| Side | 95.46% | 228,511 / 255,538 = 89.42% |

The side outlines still share most of their area. Try the side view first in a silent recognition test. Include a third worker in similar clothes and record false recognitions. The face and hair also changed in the build, so keep those out of the costume-only trial.

## Three people at the same crossing

**Design proposals.** Keep one household repair visible across garments, a narrow doubled edge finished by hand. Let Ketu echo it in the bell binding. The ferry, the repair custom and these clothing choices belong to the fiction. The [Maheshwar survey](sources/cast.md#from-reference-to-readable-form) suggests a plain field woven with two thread colours for an Ila material study. A weaver could show us how it falls when wet. The community, period, fibre, fastening and suitability for work need their own evidence.

**Dhruva wants his son to notice who is missing.** Try a broad upper-back silhouette with a short folded length spreading across both shoulders. Tuck its end before he reaches. Give him a low, close hair tie, a fuller lower cheek and a small delay before he turns his whole chest towards a voice. Keep the leading edge carefully repaired. He checks the queue while Ketu watches the bell. Test the right arm overhead. Cut back the fold if it obscures the grip or his line of sight.

**Ketu wants the second boat.** Try a longer, narrower torso with the upper cloth rolled at the high hip while he works. Leave the shoulder outline clear. Echo Dhruva’s upper lid in a face with a shallower jaw and a more exposed hairline. Give him a short, forward balance when waiting for judgement. He smooths the new binding, catches himself doing it twice and lets go. When he later sends the ferry away, let the empty hand fall without the second check. Test whether a viewer follows him from behind without seeing the repair.

**Ila decides when the conversation is over.** Give her a stable, open stance and gather the lower front clear of the step. Keep the fare fold high on one side and the other hand free to receive a line. Explore a high coiled braid with a visible part, a long cheek plane and a smile that starts on one side. She closes the fold before interrupting and shifts her weight toward the boat. Test the turn, the high step and the seated pose. If viewers read her as a passenger, show someone waiting for her decision.

**First comparison.** Replace only the two men’s drapes in a rough study. Show both from behind walking to the landing, turn them toward the bell, then let them exchange places. Ask which person made the repair, which is checking the bank and who can end the lesson. Compare answers with the original and record which cues people used. The proposed shapes still need a draping trial, local review and a player test. [Review method](scene-production/cast.md#can-a-viewer-follow-the-person)
