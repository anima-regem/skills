# Evaluate a scene before scaling production

## What the evidence supports

Gómez-Maureira and colleagues found that goal wording changed exploration behaviour. Their post-game satisfaction measure showed little difference. The Level Design Book distinguishes self-tests, design feedback and blind public playtests. Matthew Gallant documents alternate inputs, navigation help and cues for interactions. Epic distinguishes frame, game-thread, render-thread and GPU times. [Playtest paper](../sources/README.md#play) · [Playtesting and profiling](../sources/studios.md#world-production-and-evaluation) · [Accessibility](../sources/studios.md#interaction-and-feedback)

## Proposed review protocol

### Choose one question per pass

| Question | Evidence to capture | A result that changes the next decision |
| --- | --- | --- |
| Did they notice it? | First approach, camera direction, hesitation and unprompted recall | Walked past twice and recalled nothing. Test a new sight line before adding text. |
| Could they do it? | Input, selected target, first visible response, commit and exit times | Repeated valid input with no response. Inspect selection and feedback. |
| Did they understand it? | Ask what changed and what will happen next, then change the context | Finished with prompts but predicted the wrong consequence. Rework the reaction. |
| Did they care? | Ask which moment mattered and why, including “none” | Correct retelling with no motive attributed to the characters. Revisit the choice or listener. |
| Did the build sustain it? | Target device, build, resolution, settings, live frame times and peak memory | Hitches at the reveal. Isolate streaming, animation and rendering on the same route. |

### Prepare a blind pass

Write the expected observation and what would contradict it before showing the scene. Invite participants with varied familiarity with games, the setting and the target access needs. Obtain permission for recording and use anonymous run IDs. Use the intended instructions verbatim. Record unsolicited help and where it occurred.

When testing discovery, give different first-time players the alternatives. A player who already learned the signal carries that knowledge into the next run. Keep starting position, light, controls and background audio fixed. Record version, route, prompts, retries, interruption and exact words in separate columns from interpretation. Report counts with denominators and exceptions. A small formative pass identifies problems worth revisiting.

After play, ask “What were you trying to do?”, “What happened when you stopped?” and “What did the other person want?” Let a player show the relevant moment. Preserve disagreements. Try the smallest change that distinguishes competing explanations with a fresh player.

### Exercise access and failure

- Test remapping and a toggle or timed alternative for holds. Verify instructions and button glyphs update. Match the same action, cancellation and retry outcomes.
- With sound muted, check speaker identification, captions for meaningful sounds, readable duration and a visible consequence. With reduced vision, check directional sound, focus cues and control changes. Avoid relying on colour alone.
- Check subtitle wrapping, persistent names, longer translations, contrast against moving backgrounds, camera shake options and reduced motion. A simulated pass helps find omissions. Involve players who use the options for usability evidence.
- Replay from a clean start and a restored checkpoint. Interrupt on each side of the state change. Confirm save state, prop ownership, actor positions, queued speech, control and cues agree.

### Measure the packaged route

Set a device and frame budget first. For example, 60 frames per second gives 16.67 ms per frame and 30 gives 33.33 ms. Record live frame times for a cold traversal and a repeat. Include median, 95th and 99th percentiles, worst frame, memory peak and markers for major events. Keep fixed-step renders for motion review.

In Unreal, use `stat unit` to identify a candidate bottleneck. Frame, Game, Draw and GPU overlap. Adding them double-counts work. Repeat a failing view with reduced resolution, then with one expensive layer disabled. Compare traces at the same point. If hitches occur only on cold entry, inspect asset loading and shader work. Document platform gaps and repeat on each intended target.

### Close the handoff

Record one row per failed moment. Include build, timestamp, input, expected outcome, actual observation, proposed cause, next owner, one change and the rerun result. A movement trace can establish timing. A comprehension claim needs player evidence. Keep untested proposals labelled until the matching check runs.
