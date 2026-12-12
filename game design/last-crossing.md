# The Last Crossing · a worked production brief

**Question.** Can a player who has never heard this story understand why Ketu waits for another passenger and later chooses to stay behind?

## Existing story and prototype evidence

Dhruva, a retired soldier, teaches his adult son Ketu that two bell strokes mean someone remains ashore. The boat must wait. Ketu repaired the bell and wants responsibility for a second crossing. Ila manages the fares. Later, as Ketu, the player holds the ferry for another person. Ketu then sends it away while he is still ashore.

The family, their service and the bell code are inventions for *Where the Earth Remembers*. The Narmada is the geographic setting. The household, signal and props carry no claim of historical attestation. The existing UE 5.5.4 lesson covers the demonstration and family conversation. The east bank belongs to the larger six-scene arc.

The earlier packaged Linux route completed one silent short tug and two strokes. The performance used adapted MakeHuman geometry, Carnegie Mellon dialogue motion, a shared skeleton and Poly Haven pier and cargo assets. Dialogue was subtitled and unvoiced. These earlier observations set the baseline for the next experiment.

| Earlier observation | What it establishes | Open question |
| --- | --- | --- |
| All 30 finger joints influenced vertices. Local digit rotations varied by less than 0.001° in both dialogue clips. Ketu’s right hand turned 79.62° in one. | Wrist motion and digit articulation can fail independently. | Do a calibrated thumb and finger pose make his work legible? |
| Two right index pivots lay outside the imported finger, 1.20 and 2.66 cm from the nearest surface. | There is a fit issue before animation. | Can he close around the repaired cord without collapsing the mesh? |
| Wrist target error was 64.09 cm on approach at frame 315 and at most 0.03 cm over holds 321–322, 355–370 and 403–418. | The offset wrist target followed the cord during measured holds. | How fast did the hand enter, and where were the palm and fingertips? |
| A fixed-step recording showed the scripted route. | Timing can be inspected frame by frame. | What are live frame times, and what does a first-time player infer? |

## Proposed experiment

### Learn what to look for

Ask someone familiar with working river landings to walk through receiving a load, signalling a delay and reopening a route. Ask who notices a late arrival, what changes with water level and which parts wear first. Seek dated evidence for specific tools, textiles and landing construction. Record local terms with consent and request a read of the performed lines. Keep modern observations and authored fiction labelled in the art brief. [Ubisoft and Sucker Punch research](sources/studios.md#field-research-and-design)

### Give each person a different concern

The [ferry family comparison](ferry-family.md) measures how much of the current wardrobe is shared and proposes a different way for each person to dress for work.

| Character | What they want in the lesson | Action to block | Test |
| --- | --- | --- | --- |
| Ketu | Recognition as someone ready to run the upstream boat | He checks the new binding, lets go and searches his father’s face for a response. | With the line muted, who seems responsible for the repair? |
| Dhruva | Proof his son will notice the last passenger | Before pulling he looks beyond Ketu down the waiting lane. After the second stroke he waits for Ketu to follow his gaze. | Does the player look toward the lane? |
| Ila | To keep the crossing running while making a humane exception | She pauses counting, watches the exchange and sets one fare aside. | What did she decide and who noticed? |

Use the same garment base for an A/B costume test. Give only one version of Ketu’s wrap a small, recently repaired edge echoing his work on the cord. Compare who players think maintains the equipment. If the cue disappears at play distance, put the repair in his action. [Costume study](sources/README.md#outfit) · [Behaviour and settlement design](sources/studios.md#world-production-and-evaluation)

### Rehearse the landing

Proposed blocking, viewed from above. The open lane must be visible from the bell. Verify scale with the controller and a passing NPC.

```text
               river and departing ferry
                       boarding edge
   waiting lane  ──────────┘       bell post
   late arrival                     Dhruva
   Ila and fares       Ketu          camera
                     approach
```

Keep the route clear of baskets and simulated cloth. Put wet footprints where passengers turn and handled wear where hands actually touch. Use a moving ribbon of reeds to reveal the current from the bank. Let the cord respond to the hand during a pull. Check whether the bell sound is distinct from the river at both ends of the lane. Provide a visible second-stroke response and caption. [World guide](scene-production/world.md)

### Test one change at a time

1. **Hand fit.** Overlay Ketu’s index chain, correct fit, flex each joint and test open, grasp and release on the actual cord. Save a side view and tight crop. Compare digit rotation with the same clips. [Performance guide](scene-production/performance.md)
2. **Approach.** Rehearse Dhruva shifting weight and reaching from both sides. Record palm speed, grip orientation, sole slip and cord motion on every frame through release. Compare with correction off and on. Test a short tug, a full pull, a cancelled pull and leaving mid-recovery. [Interaction guide](scene-production/interaction.md)
3. **Meaning.** In a proposed variant, the second valid stroke prompts the ferryman to stop and look back. Keep the first sound and short-tug rules fixed. Compare the current lesson and variant with different first-time players. Ask “What will the boat do next?” before any explanatory line.
4. **Transfer.** At a later bank, present a passenger still approaching. Record whether the player independently holds the ferry and why. After Ketu sends it away, ask “Who was still on the bank?” and “Why did the boat leave?” Record answers verbatim before offering interpretations. [Exploration study](sources/README.md#play) · [Evaluation guide](scene-production/evaluation.md)

**Decision rule.** If players can ring twice but expect the boat to leave, revise the ferry’s visible response. If they predict the wait but miss the ending, change the final sight line or listener reaction. If they explain Ketu’s choice but cannot execute a pull, isolate controls and reach. No proposed variant has player results yet.
