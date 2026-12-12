# Asset sourcing and import

Do not fall back to assembling primitive boxes, spheres, and cuboids as a finished character or complex prop. Source a real asset that can clear the [quality gate](quality-gate.md), and when available assets do not exist or fail that bar, move on to [discovering creation tools and unconventional methods](quality-gate.md#discover-tools-and-break-convention).

Choose for style, format, and what must move. A skinned mesh and skeleton give a human body deformable joints. A control rig gives the animator ways to pose them. Face controls drive expressions. A ragdoll adds bodies, colliders, and joint constraints for physics. A musculoskeletal model can estimate forces or drive specialized biomechanical motion. Check the capabilities individually.

| Need | Sources to check |
| --- | --- |
| Rigged humanoids | Quaternius Universal Base Characters has a free CC0 subset in FBX and glTF. Mixamo offers humanoid characters and motions with an Adobe ID. Check terms before sharing raw files. [Quaternius](https://quaternius.com/packs/universalbasecharacters) · [Mixamo FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) |
| Fitted human parts | MakeHuman has base meshes, expression targets, hair, teeth and clothing. Check the individual item's creator and license in the pack and downloaded files. Resolve conflicting terms or choose another item. [Asset packs](https://static.makehumancommunity.org/assets/assetpacks.html) · [Attribution](https://static.makehumancommunity.org/assets/assetpacks/faq.html) |
| Conversation | Search the CMU motion database by action. Takes 18_08 and 19_08 capture the two sides of an explanation. Check the BVH converter's terms as well as the source terms. [CMU](https://mocap.cs.cmu.edu/) · [Converted BVH](https://github.com/Shriinivas/cmubvh) |
| Motion clips | Search by action and context, including carried weight, terrain, contact, or props. Quaternius Universal Animation Library 2 offers a free CC0 subset and versions with and without root motion. [Quaternius clips](https://quaternius.com/packs/universalanimationlibrary2.html) |
| Blender character controls and expressions | Blender Studio publishes finished rigs. Check each rig's credit, Blender version, and script requirements. Snow uses CC BY and has layered face controls. [Blender Studio rigs](https://studio.blender.org/characters/) · [Snow](https://studio.blender.org/characters/snow/v4/) |
| Props, environments, and 2D sprites | Poly Haven has CC0 models and textures. Kenney has CC0 2D and 3D game assets. [Poly Haven](https://polyhaven.com/license) · [Kenney](https://kenney.nl/support) |
| Ragdoll or musculoskeletal setup | Godot links a complete ragdoll demo and explains how to add physical bones to an existing skeleton. OpenSim lists downloadable biomechanics models with intended uses, limitations, and licenses. [Godot ragdolls](https://docs.godotengine.org/en/stable/tutorials/physics/ragdoll_system.html) · [OpenSim models](https://opensimconfluence.atlassian.net/wiki/spaces/OpenSim/pages/53090607/Musculoskeletal%20Models) |

1. Download from the creator or an authorized source. Record the exact asset, creator, URL, license, and any required credit with the project. Check that modification and the intended distribution are allowed, including bundled files for interactive deliverables. Inspect embedded scripts before enabling them.
2. Import into the target tool. Check scale, axes, textures, rest pose, and relevant controls. To reuse motion across rigs, map bones and check rest transforms. For engine delivery, verify baked animation and needed morph targets after export and reimport. [Godot retargeting](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/retargeting_3d_skeletons.html) · [Three.js animation](https://threejs.org/manual/pages/animation-system.html)
3. Run one representative motion or deformation test in the target environment before building on the asset. If it fails, fix the import, adapt the rig, or choose a better match.

When adapting a clip, choose whether the clip or the runtime controls the character's overall travel. After retargeting, check stride and contact timing against this character's proportions, surfaces, and props. Preserve usable motion and adjust the parts the new environment changes.

## Replace one asset in a playable scene

Save the input sequence and a camera view that exposes the change. Replay them after import. Confirm the runtime loaded the replacement by checking the actual mesh, material slots, clip duration or morph count. Some importers silently reuse an existing asset at the same path.

- **Body or clothing.** Fit accessories to the shaped body and transfer nearby skin weights. Check a blink, open jaw, raised arm and full reach. If adjacent cloth vertices snap to different surfaces at the neck and shoulder, smooth their displacement across connected edges to retain the folds. Look for floating jewelry and missing hair from the side.
- **Dialogue.** Check each actor's facing direction and source frame time. Map shoulder, elbow and wrist motion onto the target rest pose. Keep the planted stance when only a gesture is needed. Pick the clip offset, rate and weight per line. Skip a line mid-gesture and check that the speaker settles from the last pose. Inspect the fingers even when wrist tracking passes.
- **Scenery.** Fit the walkable surface to the collision plane. Check the actual deck height when a pier's origin sits below the water. Walk the route past new props. For packed glTF occlusion, roughness and metallic maps, sample as linear data and verify the R, G and B channels respectively.

## Check a moving grip

Define the expected hold frames and tolerance from the interaction before measuring. At each frame, transform the hand's grip point and the prop's moving anchor into the same space after animation and constraints. Record their distance in centimeters as CSV with header `frame,error_cm`. Keep one ordered trace per contact point.

Run the [contact checker](../scripts/check_contact.py) from the skill folder. For example, to require all 16 frames of a hold at a tolerance of 1 cm, run

```sh
python3 scripts/check_contact.py grip.csv --hold 355 370 --max-cm 1
```

The frame bounds are inclusive. A gap, duplicate, invalid distance or excessive error fails the check. Repeat for each hold. Review the reach, visible hand surface and release separately at gameplay speed. A wrist target can track perfectly while the fingers miss the prop.
