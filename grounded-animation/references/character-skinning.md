# How a skeleton moves a character

A character reaches for a cord. The shoulder lifts, the elbow unfolds, the wrist turns and the fingers close. A game can place the wrist within a millimetre of its target and still show a hand that looks frozen. To find out why, follow one piece of the performance from the recording to the surface.

## Three kinds of interpolation

**Across time.** A clip stores samples of joint motion. Between two recorded poses, the animation system evaluates curves to find the pose at the current time. A rotation halfway from 0° to 90° can give a 45° bend.

**Across poses.** The game can blend that arm motion with a walk. A mask sets which joints participate. A 50% gesture layer affects the pose even when playback time stands still.

**Across the skin.** Each corner of a mesh triangle, called a vertex, can follow several bones. A vertex near the elbow might follow the upper arm by 25% and the forearm by 75%. These weights usually stay fixed as the arm moves.

## Follow the data

```text
At authoring time
  body mesh + skeleton  →  bind pose, joint indices and skin weights
  recorded motion      →  source pose, retargeted clips and contact times
At runtime (one common pipeline)
  sample clips  →  blend local poses  →  compose parent transforms
  solve contacts  →  update affected joints  →  drive shape corrections
  deform vertices  →  render the character
```

**Start with the failure.** When the stick figure moves incorrectly, inspect the clip, retargeting and constraints. When the stick figure looks right but the sleeve folds inward, inspect the binding and deformation. When a thumb stays fixed, check whether the clip ever changes its local rotation.

Sources · [Khronos, glTF 2.0 §§3.7 and 3.11](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) · [ozz-animation, partial blend sample](https://github.com/guillaumeblanc/ozz-animation/blob/master/samples/partial_blend/sample_partial_blend.cc) · [Riot, A Rig Revamp](https://www.leagueoflegends.com/en-us/news/dev/scouting-ahead-on-asus/)

---

## Binding the surface to the rig

The **skeleton** is a hierarchy of joint coordinate frames. The **control rig** provides handles and rules for animators. The **skin** associates the visible mesh with the joints that deform it. An animator can move a hand control while the exported clip stores only the joint transforms produced by that control.

### Build one arm first

1. **Place the pivots.** Put the shoulder, elbow and wrist at the centres of rotation. Flex one joint at a time. If the forearm swings around a point outside the elbow, fix the pivot before smoothing the weights.

2. **Record the bind pose.** Save the joint transforms at the moment of attachment. The rest pose is the skeleton's default pose. A retarget pose is a calibration pose for transferring motion. These poses can differ. Preserve the original bind transforms when adjusting calibration.

3. **Assign influences.** For each vertex, store joint indices and nonnegative weights summing to one. Start with automatic weights. In the Pinocchio paper, each bone acts as a heat source in turn. Solving for equilibrium across the surface gives a smooth estimate of its influence. Blender offers automatic bone heat weights.

4. **Inspect the result.** Rotate the elbow through a deep bend, twist the wrist and spread the fingers. Paint out influence leaking from thigh to hand, or from one finger to its neighbour. After export, check weights again against the target platform's influence limit. Renormalize the retained influences if pruning is necessary.

### Check the skeleton before painting

Riot's rigging team described low thigh pivots, upper arms placed too far out and crossed, low clavicles on Lee Sin's older rig. Moving a pivot changes the arc of every descendant. Weight painting changes which surface points follow that arc.

Sources · [Baran & Popović, Automatic Rigging and Animation of 3D Characters (2007), Fig. 8](https://people.csail.mit.edu/ibaran/papers/2007-SIGGRAPH-Pinocchio.pdf) · [Blender, Armature Deform Parent](https://docs.blender.org/manual/en/latest/animation/armatures/skinning/parenting.html) · [Riot, Scouting Ahead on ASUs](https://www.leagueoflegends.com/en-us/news/dev/scouting-ahead-on-asus/) · [glTF §3.7.3](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

---

## How one vertex bends

Consider an elbow at (30, 0) cm and a nearby vertex at (32, 0). The upper arm stays still. The forearm turns 90° counterclockwise. The vertex has 25% upper-arm weight and 75% forearm weight.

### Work in one coordinate system

Use column vectors with the rightmost operation applied first. Here both the mesh and skeleton share model coordinates at bind. B is a joint's bind transform, G its current transform and p the original vertex with homogeneous coordinate 1. An inverse bind transform moves p into the joint's bind-local coordinates. The current transform takes it back through the moving joint.

```text
skinMatrix[j] = G[j] × inverse(B[j])
p_deformed    = sum over j of weight[j] × skinMatrix[j] × p
```

1. **Undo the bind.** Subtract the elbow pivot from the vertex. The forearm sees (2, 0).
2. **Apply the pose.** Rotate to (0, 2), then add the pivot back. The forearm predicts (30, 2). The stationary upper arm predicts (32, 0).
3. **Blend the predictions.** The result is 0.25 × (32, 0) + 0.75 × (30, 2) = **(30.5, 1.5) cm**. At a 45° bend the same weights yield approximately (31.56, 1.06).

### Two tests for an importer

At bind, each matrix above becomes identity. Every vertex must return to its original location within numeric tolerance. Next give a test vertex full weight on the forearm and verify its circular path. A double transform often appears when a renderer computes world positions and then applies the character's world transform again.

A common GPU path uploads one matrix per joint for this pose. The vertex shader looks up the matrices listed for its vertex, weights their contributions and sends the new position down the rendering pipeline.

In glTF, read the supplied inverse bind matrices in the skin's joint order. A vertex's joint index selects an entry in that list. If the renderer needs mesh-local output from world-space joint matrices, convert the result back to mesh space exactly once.

Sources · [Khronos, Skins tutorial and vertex shader](https://github.khronos.org/glTF-Tutorials/gltfTutorial/gltfTutorial_020_Skins.html) · [glTF 2.0 §3.7.3](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

---

## How a captured motion fits a new body

A capture gives a motion in the performer's proportions and coordinate system. A shorter actor copying precisely the same arm angles will reach a different place. Decide which parts of the action must survive the transfer. For carrying a box, those include both grips, the box width and the planted feet.

### Retarget a single gesture

1. **Inspect the source.** Read units, axis directions, handedness, frame times and rotation order. Check the actual channels. A hand and one fingertip define a direction but leave roll around it ambiguous. Use a second direction across the knuckles or a captured orientation to recover roll.

2. **Match chains and calibration poses.** Map pelvis, spine, clavicle, upper arm, forearm, hand and digits by function. Align facing, elbow bend direction, palms and thumbs. Resolve an A-pose versus T-pose mismatch here. Test a single-axis bend on both sides.

3. **Transfer the change from rest.** For matched joints with aligned parent frames, let S0 and T0 be source and target local calibration rotations. S is the animated source rotation. C converts source joint-local coordinates at calibration into target joint-local coordinates. With column vectors, a rotation-only example is

```text
deltaSource = inverse(S0) × S
deltaTarget = C × deltaSource × inverse(C)
targetLocal = T0 × deltaTarget
```

When S equals S0, the result must be T0. Keep the target's limb lengths. For chains with different bone counts, use a chain retargeter. Unreal's Interpolated mode samples the source at corresponding normalized distances along the chain.

As a check, suppose the source bends around its local X axis and C rotates X onto the target’s local Y. A 30° source bend should become a 30° bend about target Y. Copying the raw X key can twist the limb instead.

4. **Restore the task.** Scale overall travel to the intended stride. Give movement authority to either the controller or the animation root for each phase. Solve the hands against the actual box and the feet against the floor. Gleicher's paper minimizes changes across a sequence while preserving constraints. A live game can use a prepared clip with runtime corrections for moving targets.

Sources · [Gleicher, Retargetting Motion to New Characters (1998), opening example](https://graphics.cs.wisc.edu/Papers/1998/Gle98/retarget-preprint.pdf) · [Epic, IK Rig Retargeting, Retarget Pose and Chain Settings](https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.5)

---

## From keyframes to a live pose

A game can draw at 90 frames per second while an animation contains 30 samples per second. Use elapsed time in seconds to find the two surrounding keys on each track. Preserve their original timing through import.

### Sample, blend and compose

For a linear segment with distinct key times, compute the fraction u. Positions and scales can use linear interpolation. A unit quaternion represents a rotation. In glTF's LINEAR rotation tracks, spherical interpolation (SLERP) travels the short arc at constant angular speed.

```text
u = clamp((time - t0) / (t1 - t0), 0, 1)
position = (1 - u) × p0 + u × p1
if dot(q0, q1) < 0: q1 = -q1
rotation = slerp(q0, q1, u)
```

For keys at 0 and 40 milliseconds, a sample at 10 milliseconds gives u = 0.25. A 90° single-axis bend has reached 22.5°. A half-strength layer over a matching neutral pose would show an 11.25° bend with SLERP. The skin weights still sum to one.

A quaternion and its negative describe the same orientation. Aligning signs avoids a long turn. Near identical rotations, normalize a linear blend for numerical stability. Respect the declared sampler. STEP holds a key. glTF CUBICSPLINE uses stored tangents and normalizes the resulting rotation.

**Blend poses in local space.** Start with walking. Give the gesture layer zero influence on the legs and a gradual increase up the spine. Multiply the gesture's blend amount by the mask for each joint. For an additive layer, first define the reference pose from which its offsets were computed.

**Compose the hierarchy.** Forward kinematics propagates local joint transforms from parent to child. In our convention, G_child = G_parent × L_child. Turning a shoulder moves the wrist even if the wrist's local rotation stays constant. Refresh affected descendants after changing a parent.

### Where a game chooses the next pose

Ubisoft's Simon Clavet describes matching the current pose and desired future movement against captured frames, then blending into the selected sequence. For an interrupted gesture, Daniel Holden's dead blending example extrapolates the outgoing pose from its velocity while fading into the next clip. Neither operation supplies missing finger articulation.

Sources · [glTF §3.11 and Appendix C](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) · [ozz-animation, SamplingJob through LocalToModelJob](https://github.com/guillaumeblanc/ozz-animation/blob/master/samples/partial_blend/sample_partial_blend.cc) · [Clavet, GDC 2016 session overview](https://www.gdcvault.com/play/1023280/Motion-Matching-and-The-Road) · [Holden, Dead Blending](https://theorangeduck.com/page/dead-blending)

---

## Keeping a hand on a moving prop

Forward kinematics asks where the hand ends up given the joint angles. Inverse kinematics (IK) starts with a desired hand position and solves for a pose that reaches it. A plausible grip also needs palm orientation, finger closure and a body that can support the action.

### Solve the grip in the prop's frame

Define a grip frame on the prop and a matching socket in the hand. Let P be the prop's world transform, A the grip frame relative to the prop and H the socket relative to the hand. Give both sockets matching axis conventions or include a fixed alignment rotation.

```text
desiredHandWorld = P × A × inverse(H)
handTargetInRig  = inverse(rigWorld) × desiredHandWorld
```

The inverse socket offset puts the palm at the grip even as the prop rotates. Verify the identity desiredHandWorld × H = P × A. Reusing a constant offset in world space can hide a palm error as the wrist turns.

1. **Reach.** Let the authored clip lead. Start turning the torso and opening the hand before contact. Ramp the constraint in as the hand approaches. Use an elbow guide to choose a comfortable bend direction.

2. **Hold.** Update the target from the moving prop at the same simulation time as the pose. Keep the palm aligned. Close the digits around the actual radius. If the shoulder-to-target distance exceeds the sum of the arm lengths, move the body, step closer or reject the interaction.

3. **Release.** Open the hand, fade the constraint and preserve the outgoing motion. For a planted foot, apply the same reasoning to the heel and ball of the foot in the supporting surface's local frame. Smooth the correction into adjacent free frames.

### How this changed a shipped game

In Uncharted 4, Naughty Dog let players steer reach angle and distance. Full-body IK coordinated four limbs and the skeleton root. The greater range allowed designers to spread handholds farther apart, so the climbing route became less obvious.

Sources · [Naughty Dog, Reaching out](https://blog.playstation.com/2022/10/18/naughty-dog-breaks-down-uncharted-4s-climbing-evolution-as-uncharted-legacy-of-thieves-collection-launches-on-pc-this-week/) · [Epic, Two Bone IK](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprint-two-bone-ik-in-unreal-engine?application_version=5.5) · [Kovar, Gleicher & Schreiner, Footskate Cleanup for Motion Capture Editing (2002)](https://graphics.cs.wisc.edu/Papers/2002/KSG02/cleanup.pdf)

---

## When the skeleton looks right

Linear blend skinning averages the positions predicted by the joints. That average can shrink the surface. In a cross-section through a twisting forearm, let two equal influences send a point to (2, 0) and (-2, 0). The average lands on the axis at (0, 0). The visible radius has collapsed.

### Choose a correction that fits the defect

**A twisting wrist narrows.** Inspect the roll and distribute twist along supporting joints with graded weights. If the runtime supports dual quaternion skinning, compare it on the same twist. It blends rigid transforms and avoids this collapse. Nonuniform scale and shear need additional handling. Check the exported result in the target renderer.

**An armpit caves in only at certain angles.** After weights and pivots are sound, sculpt a corrective shape at the problem pose. Store the displacement in the space expected by the deformer. Pose space deformation uses nearby examples to predict offsets. A radial basis function gives each example a response based on distance in pose space. Test halfway between examples and at combined raise and twist.

**A collar separates from the neck.** Fit the cloth in the bind pose, allowing a small clearance. Transfer nearby body weights onto the tight seam. One method projects onto a body triangle and interpolates its three weight sets at the hit point. Restrict the source region so the collar cannot pick up jaw weights. Test head turns and shoulder lifts together. Reserve free movement for loose fabric.

**The jaw moves but the lips stay rigid.** Inspect the facial curves and morph targets. A morph stores per-vertex offsets. For a glTF-style pipeline the base position plus the weighted offsets enters skinning. A corrective sculpt made on a posed mesh must be converted into the expected input space or applied by a matching post-skin deformer.

Sources · [Kavan et al., Geometric Skinning with Approximate Dual Quaternion Blending (2008)](https://users.cs.utah.edu/~ladislav/kavan08geometric/kavan08geometric.pdf) · [Lewis, Cordner & Fong, Pose Space Deformation (2000), §§3.2 and 5](https://www.cs.toronto.edu/~jacobson/seminar/lewis-et-al-2000.pdf) · [Blender, Data Transfer](https://docs.blender.org/manual/en/latest/modeling/modifiers/modify/data_transfer.html) · [glTF §3.7.2.2](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

---

## Why the fingers stayed curled

In the Unreal ferry lesson, Ketu gestures while talking. The right hand travels, but the fingers keep nearly the same shape. The following measurements come from the project's exported assets and packaged run. They illustrate a diagnostic method for other characters.

### Inspect the mesh and the clip independently

**Binding.** Reimporting Ketu's FBX into Blender 4.3.2 showed that all 30 articulated finger joints across both hands influenced vertices above 1% weight. The three right index joints influenced 196, 205 and 157 vertices respectively. The sets can overlap.

**Alignment.** Two right index pivots sit outside the bind mesh. Their nearest surface distances are 1.20 and 2.66 cm in the imported FBX. To reproduce, put the joint heads and body triangles in the same space, check the silhouette from above and query the nearest triangle. Verify scale before reporting centimetres.

**Motion.** For every frame of both imported actions, compare each normalized local rotation q with its first sample q0. The angular distance is 2 × acos(clamp(abs(dot(q0, q)), 0, 1)) in radians. Convert to degrees and take the maximum.

| Clip | Samples | Right hand peak | Largest finger change |
| --- | --- | --- | --- |
| Explain | 1,015 | 79.62° | Below 0.001° |
| Answer | 485 | 47.96° | Below 0.001° |

The converter used shoulder, elbow, hand and index landmarks to orient the arm and palm over an idle pose. It left individual finger tracks on that base pose. First fit the mesh to the shared pivots and flex each joint alone. Then try relaxed, open and closed poses with independent thumb control. Test an interrupted grasp.

### A second test caught a different problem

The bell trace compared a wrist position with a fixed world-space offset against a moving cord. It recorded 64.09 cm at frame 315 during approach and at most 0.03 cm in hold windows 321–322, 355–370 and 403–418. Frame 315 precedes the grip. Its distance alone says nothing about smoothness. Measure consecutive frames for speed changes and inspect the palm and fingertips separately.

Ila's neckline required a surface fix. Fitting the collar to the neck and transferring nearby skin weights closed a visible gap in the reviewed close-ups during a head turn and raised-arm gesture.

Evidence · Project FBX reimport and packaged UE 5.5.4 trace. The two dialogue takes are CMU 19_08 and 18_08. [BVH conversion archive](https://github.com/Shriinivas/cmubvh)

---

## A repeatable test for a new game

Choose one short action that exposes the rig. Have two characters of different proportions walk to a handle, reach, hold it while it moves, release and turn away. Save the same inputs and camera for each test. Include a cancelled reach and an out-of-range start.

### Where to implement each step

**Unreal Engine 5.5.** Create source and target IK Rigs. Set a retarget root, map chains and align retarget poses in the IK Retargeter. Preview the baked clip. In the Animation Blueprint, use Two Bone IK for a hand goal and elbow guide. Pose Driver can drive corrective curves from bone motion. Epic labels it experimental in 5.5. [Retargeting](https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.5) · [Two Bone IK](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprint-two-bone-ik-in-unreal-engine?application_version=5.5) · [Pose Driver](https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-driver-in-unreal-engine?application_version=5.5)

**Unity.** Configure a valid Humanoid Avatar for each compatible humanoid. Reuse the Animator Controller on the second model. Compare the same clip on both before adding prop constraints. [Unity, Retarget humanoid animation](https://docs.unity3d.com/Manual/Retargeting.html)

**Godot.** Select the imported Skeleton3D, assign a BoneMap and configure the SkeletonProfileHumanoid mapping. Inspect bone rests, scale and root motion after import. [Godot, Retargeting 3D Skeletons](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/retargeting_3d_skeletons.html)

### What to record

| Symptom | First isolation test |
| --- | --- |
| Mesh jumps at load | Pose at bind. Inspect joint order, axes and inverse binds. |
| Elbow bends backward | Display the calibration pose, bend plane and elbow guide. |
| Hand tracks, fingers freeze | Compare local digit curves, then flex one weighted joint. |
| Hand slides while holding | Graph grip position and orientation error in prop space. |
| Feet drift after cooking | Compare root travel and heel paths before and after compression. |
| Sleeve clips only in motion | Inspect seam weights at combined shoulder and neck extremes. |

Pick tolerances from prop size and camera distance before testing. For a planted foot, track tangential drift relative to its support and sole penetration. For each intended hold, save the peak error and its frame, flag missing samples and review approach and release at gameplay speed. Repeat on the packaged build at representative frame rates and levels of detail.

**Report the result.** Save the asset revision, clip time, rig and camera, test inputs, expected contact interval, measurement units and worst frame. Keep a close-up alongside the trace. A numeric pass on a wrist socket leaves individual fingertip contact unverified.

Riot traced visible foot drift in League of Legends to errors accumulating down the joint hierarchy. They tightened compression error margins for joints with longer descendant chains. Compare the final contact path as well as the local keys. [Riot, Compressing Skeletal Animation Data](https://www.riotgames.com/en/news/compressing-skeletal-animation-data)
