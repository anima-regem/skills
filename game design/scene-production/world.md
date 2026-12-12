# Build a place around the route people use

## What teams report

Sucker Punch developed architectural rules before giving towns distinct purposes. Limiting foliage variety helped regions read at speed. Wind affects leaves, particles, cloth and ropes. Directional effects can point toward a destination across an obstacle. Guerrilla describes artist-defined rules for placing content around a moving player and routines that make settlements legible. [Chiew](../sources/studios.md#field-research-and-design) · [Wang, Vainio, van Muijden and de Vries](../sources/studios.md#world-production-and-evaluation)

The Knossos team had to reconcile indoor, outdoor and covered views. The procedural generation survey describes separate methods for plants, terrain, roads and buildings. These give teams different ways to acquire a place’s geometry. [Site capture](../sources/README.md#site) · [Procedural survey](../sources/README.md#survey)

Miyazaki relates traversal ability to vertical stage design. Naughty Dog’s lighting and vegetation distinguish two locations, while Nixxes describes relighting after atmosphere and intensity changes. [Miyazaki](../sources/studios.md#field-research-and-design) · [Dornbush and Huijbregts](../sources/studios.md#world-production-and-evaluation)

## Production method to try

### From reference to layout

1. **Map a working day.** Trace how people, water, loads and waste arrive, wait and depart. Place storage where someone can use it. Mark who owns each repair. Record seasonal waterlines, shade and sound changes. Keep contemporary observations dated when inventing an earlier setting.
2. **Plan coverage.** On a permitted site visit, capture context, a measured object, overlapping views around corners and close material samples. Include the underside of the shelter and a shared reference spanning both light conditions. Mark holes, glare, moving leaves and water for reconstruction. Retain a scale check independent of the reconstruction.
3. **Paint the decision.** Pick the first useful view, the place the player chooses a path and the reveal on return. Make a value sketch at each. Give the destination a distinct shape with a second cue visible at ground level. Use one dominant vegetation family or architectural rhythm per area and record exceptions.
4. **Block with the controller.** Use simple volumes at measured scale. Move, turn, carry, pass an NPC, stop beside the prop and back away while rotating the camera. Test the shortest and widest actor. Record the narrowest comfortable passage, turn radius, reachable height and camera clearance. Send those dimensions to kit and animation owners.
5. **Recheck after art.** Replace a single corner with production geometry. Compare navigation edges, collision, feet, sight lines and camera movement. Run the route in reverse before repeating the kit.

### From blockout to a believable surface

Build one floor, edge, post, corner and transition with shared pivots and snapping dimensions. Keep a small set of trims and tiling materials. Reserve unique geometry for contours, touch points, damage with a cause and the story prop. Check imported scans for baked shadows and world scale. Build simple collision where rough surfaces snag movement.

Read the source material convention before connecting textures. Identify colour data, linear scalar masks and normal convention. Preview base colour, normal, roughness and metal response independently. Inspect a dry and damp patch under neutral moving light. If both gleam identically, inspect channel packing and colour space before adjusting exposure. Different rendering conventions can require conversion. [Lagarde and de Rousiers](../sources/studios.md#world-production-and-evaluation)

Choose a lighting direction that exposes the player’s next decision. Test foreground face, hand silhouette and distant landmark against the brightest water or sky. Walk between shelter and open ground. Check exposure recovery, shadow continuity, reflections, fog and the same transition in reverse. Repeat after a platform quality change.

### Repetition, weather and sound

- **Placement.** Hand-place the route, landmark, interactable surfaces and important negative space. For repeated vegetation, mask by elevation, wetness, slope and foot traffic. Exclude the camera corridor and contact areas. Save a seed and artist overrides. Change a path and regenerate to reveal dependency errors.
- **Streaming.** Travel at the fastest supported speed, rotate quickly and revisit a saved position. Check when collision, visible geometry, audio and NPCs become available. Protect persistent object state across unloading. Inspect distant silhouettes for popping and test memory after repeated traversal.
- **Motion.** Drive shared gust direction and strength, then vary stiffness, delay and recovery by material. Keep current, wake and wind separately controllable. Inspect the boundary under shelter, roots at ground level, the contact between hull and water and an actor brushing past foliage. Verify a held rope can stay constrained.
- **Audio.** Separate background beds, localized sources, contact transients and score. Trigger a footfall from the actual surface and a mechanical sound from the confirmed action. Test front, behind, around a corner and with the camera turned away. Leave space for speech. A recurring musical idea can change with the relationship. Test what survives when the music is muted. [Epic and McCreary](../sources/studios.md#interaction-and-feedback)

**Handoff.** Supply the three gameplay views, measured route, kit pivots, interactive anchors, protected areas, lighting condition and a reproducible walk. If the destination vanishes after dressing, disable clutter, haze and moving effects separately to locate the cause.
