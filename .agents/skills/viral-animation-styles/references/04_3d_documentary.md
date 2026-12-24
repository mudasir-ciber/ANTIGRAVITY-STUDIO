# Style Playbook: 3D Documentary

**When to use:** Dramatic 3D environments, physical props, mystery/rescue scenes, atmospheric depth & lighting
**Total Motion Blueprints:** 10

> **Adaptation Rule:** NEVER copy the example topic/text literally. Study the camera movement, lighting, layering, 30fps timing beats, and easing curves below, then build a 100% custom animation tailored to the **current video's exact spoken dialogue, names, locations, dates, and `REFERENCE_BIBLE.md` palette** using local Three.js / Headless Chrome CDP 3D / GiveMotion / Blender 5.3 (Eevee) at the user's chosen aspect ratio.

---

## 1. Book of the Oracle (4s)
**Concept:** Five pages turn as a brass key rises from the binding, spins and comes to rest in a shaft of sunlight.

Create “Book of the Oracle”, a continuous four-second 3D documentary shot. An ornate antique key lifts from the fold of an open astronomical book on a stone plinth. Five vellum leaves flip while the key rises and spins. The key slows into a diagonal hover in a shaft of temple sunlight. Ground the unusual action in the weight of the metal, the flex of thin paper and moving contact shadows.

Work locally in a new scene. Preserve existing projects and save to new paths. Check for an available local Blender installation or connected local Blender MCP. Prefer Cycles with the available GPU. If unavailable, use local WebGL with true mesh geometry, physically based materials and deterministic frame stepping. Avoid paid services, cloud rendering and generative video.

Source and framing
• If I provide Oracle-Book-Daylight.blend, use its animated scene, wide camera, packed geometry, materials, page prints and animation curves. Start the matching sound file on frame 1 if supplied.
• Otherwise match my temple reference. Preserve the original statues, distant architecture, title, atmospheric depth and upper-left sunlight. Project the temple as a backdrop, filling the doorway behind the original key from the adjacent stonework. Check that no baked key remains. If the scene and reference are both missing, ask for the temple reference.
• Work in 16:9. Frame the open book at bottom center, spanning about 35% of the frame width in the final view. Keep the leather board and ribbon visible. The key finishes just right of center, tilted about 34° clockwise from vertical with the crown on the upper right, its projected height near 40% of frame height. Preserve space between the key and the title.

Materials and light
• Build an open oxblood leather volume with separate cover boards, aged brass corners, a stitched fold, gently uneven layers of thin ivory parchment and a narrow burgundy silk marker. Let the page blocks curve at the spine. Place it on a low dark stone plinth.
• Print fine astronomical plates on both faces of the leaves. Use circular star charts, discreet red and brown borders and restrained serif type. Bind each design to its surface so it travels with the paper and the reverse side reads correctly. Make the paper subtly translucent along the edges with fine surface grain.
• Use the temple’s directional light with a broad soft daylight fill reflected from the stone. Keep the paper matte, the spine in shadow, and the contact shadows soft but visible. No emissive book materials, orange glow, light leaking from the seam, sparks from the pages or glowing page edges. Only sparse pre-existing dust in the surrounding sunbeam.
• Model both faces of the key with open scrolls, a top loop, tiny beads, a central rosette, turned collars, engraved shaft and notched teeth. Contrast polished rims with weathered gold and dark recessed ornament. Move a narrow reflection across the bevels as the key turns.

Animate at 30 fps. All timings share one timeline.
• Frames 1–17. Begin with the small foreshortened key along the fold. Lift the crown first, tip the key upright and draw it toward the camera so it clears the book. Start the first page on frame 2. Push the camera in gently while preserving the edges of the original composition.
• Frames 18–56. Continue the axial spin without wrapping angles. Show the reverse and the edge. Reach the high point at frame 44 and let the key slow to an almost face-on view around frame 56. Keep the key in front of turning pages. Check clearance around the teeth and crown on every frame.
• For the local axial rotation use continuous Euler degrees at these frames. Frame 1 is −180°, 5 is −161°, 11 is −59°, 17 is 47°, 24 is 132°, 33 is 236°, 44 is 321°, 56 is 359°, 70 is 350°, 88 is 347° and 120 is 352°. Keep tilt, lift and axial rotation independently editable.
• Turn five individual sheets from right to left over frames 2–29, 10–36, 18–45, 27–56 and 38–70. Pin each sheet to the binding. Use a dense deformable mesh with a curl travelling from the outer edge. Preserve arc length, let the corners lag slightly and settle the paper into the curved stack. Overlap the turns. Keep the print in place and the sheets separated.
• Frames 57–120. Let the spin settle with a small downward drift. The last sheet settles by frame 70. Keep the remaining hover quiet, with subtle reflections and sunlit dust.

Review and delivery
For a new look, show frame 51 with two leaves in motion for approval before rendering the full 4K sequence. Provide a short motion review if requested. Layer five soft paper flutters and page landings under the turn, a low room rumble, air passes and a restrained metallic accent at the top of the lift. Leave out music and narration.

Export 120 continuous frames at native 3840 × 2160 and 30 fps with natural motion blur. Deliver a clean H.264 MP4, a MOV with sound, a separate 48 kHz stereo WAV and the editable Blender file with its textures packed. Reopen the exports and verify duration, frame continuity, sync, paper shadows, the book’s lower edge and the final pose.

---

## 2. Alpine Rescue (5s)
**Concept:** A rescue roster scrolls to Scout. A helmet reflection leads into a three-quarter portrait as the scout takes hold of her harness.

Create “Alpine Rescue” as a finished 5-second, 16:9 animation in one continuous shot. A rescue roster scrolls to Scout. A helmet reflection leads into a three-quarter portrait as the scout takes hold of her harness. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Stage an unbranded alpine rescue selector on warm stone white. On the right, a waist-up scout looks left in a red helmet, raised snow goggles, ochre shell, olive gloves, webbing and metal carabiners. One hand grips the shoulder strap, the other hangs naturally. Left side has “ALPINE RESCUE”, 01 Scout, 02 Medic, 03 Climber, 04 Pilot. Thin rules divide rows. Use a charcoal active strip with a slim orange leading edge.

Prefer Blender Cycles with a short preview pass. Block the foreground occluder, subject, practical light sources and distant set in real depth. Model any surfaces the lens will reveal. Set plausible scale, roughness and contact shadows. Use motivated light, one continuous camera path and a controlled focal plane. Keep the blacks textured and highlights below clipping.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–43  Begin near a brushed buckle. Rise along the diagonal strap on a short arc, rolling a broad white reflection across the goggles as the camera reveals the face. Keep clear separation between helmet and background.
• Frames 15–78  Slide the four labels onto a common left edge as the active strip skims up from Climber through Medic to Scout. Let the orange edge lead by three frames and compress against its stop. Invert the type only inside the moving strip.
• Frames 36–102  On selection, turn the scout’s shoulders toward the list by 7°. Raise the gloved hand onto the harness. Constrain fingertips at contact, pull the strap snug and feed a smaller delayed rotation into the chest buckle. Keep the gaze fixed on the top row.
• Frames 74–128  Let the hanging clip swing once under gravity. Ease to the source crop, with a slight chin lift as the hardware rests and full material detail returns.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check hand anatomy and strap clearance. If only flat art is available, hold the grip as supplied and animate tension, hardware and breathing on separate depth layers. Optional buckle click at frame 72. Compare the hold to the reference side by side. Inspect frames 19, 41, 77 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 3. Summit Club (5s)
**Concept:** The camera clears a foreground climber to find a tiny summit diorama. A miniature hiker raises both arms as the valley comes into focus.

Create “Summit Club” as a finished 5-second, 16:9 animation in one continuous shot. The camera clears a foreground climber to find a tiny summit diorama. A miniature hiker raises both arms as the valley comes into focus. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Construct a miniature alpine ridge in sunlight. Central painted climber on an ivory circular base, cyan jacket, red pack, yellow trousers, dark boots and gloves, both hands finishing in victory signs. Another figure with an axe looms soft left, a third celebrates far right. Jagged dark rock breaks through wind-scoured snow. Use a distant glacial valley, warm backlight right and cool sky fill. Preserve the scale of a tabletop collectible.

Prefer Blender Cycles with a short preview pass. Block the foreground occluder, subject, practical light sources and distant set in real depth. Model any surfaces the lens will reveal. Set plausible scale, roughness and contact shadows. Use motivated light, one continuous camera path and a controlled focal plane. Keep the blacks textured and highlights below clipping.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–40  Start behind the blurred foreground backpack. Track right across the ridge with a 70 mm macro feel. Let the near figure wipe past quickly while distant peaks barely move. Transfer focus from a crystal edge to the central boots.
• Frames 15–66  Rise along the centre figure. Keep both soles pinned to the base as knees extend and the torso lifts. Swing arms into a wide V with the elbows following shoulders and the second glove arriving four frames later. Keep the pre-shaped fingers intact.
• Frames 43–93  Travel through a low 12° arc around the base. Let the pack take a small delayed settle. A few loose snow grains blow off the ridge into side light. A smaller echo of the gesture appears in the far figure.
• Frames 76–128  Float back to the wider hero angle as a shaft of sun clears the distant saddle. Land focus on the central face and jacket. Keep both other climbers visibly softer.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
If using a rigid figurine, animate articulated pieces about their seams. Prevent foot skating, snapped elbows, oversized snow and artificial lens streaks. Optional breeze lifting at 56. Compare the hold to the reference side by side. Inspect frames 19, 48, 79 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 4. Signal 88 (5s)
**Concept:** An analogue tuner locks onto FM 88. Its warm picture wakes up in curved glass and reaches the headphones across the desk.

Create “Signal 88” as a finished 5-second, 16:9 animation in one continuous shot. An analogue tuner locks onto FM 88. Its warm picture wakes up in curved glass and reaches the headphones across the desk. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build a night desk by a broad blue-violet window. A small silver CRT on a timber speaker sits left of centre. Put a vintage tuner in front, coiled lead, cassette stack, over-ear phones on a stand and a second radio near the edge. Give the tube convex glass, a recessed amber landscape display with exact pixel text “FM 88”, tiny coloured controls and a thin sky reflection. City lights beyond the window stay defocused.

Prefer Blender Cycles with a short preview pass. Block the foreground occluder, subject, practical light sources and distant set in real depth. Model any surfaces the lens will reveal. Set plausible scale, roughness and contact shadows. Use motivated light, one continuous camera path and a controlled focal plane. Keep the blacks textured and highlights below clipping.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–42  Open at tuner height with sharp scale marks. Truck sideways past the coiled cable and rotate the knurled dial. Link the mechanical tuning needle to the dial and let it correct back a fraction at the 88 mark.
• Frames 22–74  As the needle slows, tilt up toward the curved tube. Condense a dim amber raster to a narrow band then open it smoothly to the masked screen bounds. Reveal the landscape and lock the two digits in close succession.
• Frames 46–99  Slide at a tangent to the CRT face. Reflected window bars drift over the curved surface while the internal image stays fixed to the phosphor layer. Feed a low amber bounce across the wood and along the nearest headphone cup.
• Frames 74–128  Ease backwards until the cassette stack and stand frame the right side. Let the final status lamp settle and leave a steady readable signal against distant cold bokeh.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Keep the text parallel to the display behind glass. Check moiré and lamp exposure on a compressed preview. Optional quiet tuning sweep locking at frame 62. Compare the hold to the reference side by side. Inspect frames 26, 51, 77 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 5. The Last Rental (4s)
**Concept:** A grey rental van turns into the last bay. The final van turns electric yellow as the camera finds its spot.

Create “The Last Rental” as a finished 4-second, 16:9 animation in one continuous shot. A grey rental van turns into the last bay. The final van turns electric yellow as the camera finds its spot. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Recreate a miniature open-sided parking deck, cool slate-blue concrete with two diagonal rows of small grey vans and one acid-yellow van in the nearest left bay. Preserve the upright “Van Rental” sign, thin safety rails, dark ramp at right and visible floor slabs. Match the dominant isometric perspective with a long lens. Instance the grey bodies and give the featured van its own wheels, paint and suspension.

Prefer Blender Cycles with a short preview pass. Block the foreground occluder, subject, practical light sources and distant set in real depth. Model any surfaces the lens will reveal. Set plausible scale, roughness and contact shadows. Use motivated light, one continuous camera path and a controlled focal plane. Keep the blacks textured and highlights below clipping.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–35  Start just below the leading slab. Crane over the guard rail to reveal repeated roofs sliding into perspective. The nearest pillar makes a clean moving wipe. Leave the last bay empty for a moment.
• Frames 14–56  Track a van driving down the aisle. Follow a tight reversing arc into the near left bay, nose facing the aisle, as two neighbours creep the last few inches into their own bays. Brake them three frames apart. Rotate wheels by travel divided by radius. Keep the far row still as a depth reference.
• Frames 38–76  As the foremost van crosses its parking line, pass a sharply masked change of material from the rear doors to the front bumper, following the parking line as the van backs in. Yellow paints the body, leaving windows and tyres dark. Reflect a small pool of yellow on the concrete.
• Frames 55–99  Let its springs dip once at the stop. Orbit outward by 8° to bring the sign and ramp into the final high three-quarter composition. The lead van is the only saturated object.
• Frames 100–120  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check wheel contact and spacing, rail clearance and exactly one yellow van. No floating selection icon. Optional tyre roll into a soft suspension stop at 62. Compare the hold to the reference side by side. Inspect frames 18, 43, 58 and 99 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 120 frames, the 4-second duration and the still ending.

---

## 6. Forest Arcade (5s)
**Concept:** Leaves part to reveal a forgotten arcade cabinet. A joystick snaps back, waking a tiny spaceship in the screen.

Create “Forest Arcade” as a finished 5-second, 16:9 animation in one continuous shot. Leaves part to reveal a forgotten arcade cabinet. A joystick snaps back, waking a tiny spaceship in the screen. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build a weathered turquoise arcade machine among damp ferns, moss, vines and high trunks. Match the leaning cabinet, coral control lip, inset tube, tiny white triangular ship and pink-blue “ORBIT” marquee. Keep chipped paint along edges and dull untouched surfaces. A soft upper-right sunbeam separates leaves from the darker rear canopy. Model foliage at distinct distances with stable roots.

Prefer Blender Cycles with a short preview pass. Block the foreground occluder, subject, practical light sources and distant set in real depth. Model any surfaces the lens will reveal. Set plausible scale, roughness and contact shadows. Use motivated light, one continuous camera path and a controlled focal plane. Keep the blacks textured and highlights below clipping.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–46  Begin behind a very near, defocused fern. Travel forward and slightly left between two fronds. Brush the closest leaf aside with a travelling bend from stem to tip. Its return must clear the machine. Focus comes off the dew and onto the joystick.
• Frames 22–73  A falling bead catches sunlight en route to the panel. At contact let the loose joystick tip a few degrees and spring upright. Run a dim electrical lift across the marquee letters as the camera rises. Keep the forest exposure constant.
• Frames 47–98  Wake the tube with a restrained green-grey scan. Send the white ship in a quick banking path across the screen behind its bezel. Let passing pixels illuminate the inside rim. Resolve the neon lettering in a single staggered ignition.
• Frames 79–128  Ease around the front corner into the source’s low wide view. Bring one diagonal shaft through a moving gap in the leaves. Settle the ship near screen centre and let a few specks cross the light.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check all foliage for intersection, legibility of ORBIT and that light reaches only nearby surfaces. Optional stick click at 49 followed by a short arcade note. Compare the hold to the reference side by side. Inspect frames 26, 52, 82 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 7. Pocket Racer (4s)
**Concept:** A blue handheld racer springs to life. A miniature car sweeps around a bend while the camera turns over a repair bench.

Create “Pocket Racer” as a finished 4-second, 16:9 animation in one continuous shot. A blue handheld racer springs to life. A miniature car sweeps around a bend while the camera turns over a repair bench. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build a royal-blue moulded handheld on a dark green gridded cutting mat under warm slatted window light. Match the two recessed control wells, yellow cross pad on the right and twin buttons on the left, paired vents, thick clear screen, coastal race and white “TURBO” lettering on the top bezel. Place loose batteries above left, fine pliers, instruction sheet, badge, driver and lamp base round the edges. Use rounded seams, slight plastic wear and a separate scene rendered onto the screen.

Prefer Blender Cycles with a short preview pass. Block the foreground occluder, subject, practical light sources and distant set in real depth. Model any surfaces the lens will reveal. Set plausible scale, roughness and contact shadows. Use motivated light, one continuous camera path and a controlled focal plane. Keep the blacks textured and highlights below clipping.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–33  Start looking along a loose cylindrical battery as it rolls a short distance and stops against its neighbour. Move over it on a clockwise arc toward the console. Take focus past the mould seam to the near yellow button.
• Frames 17–57  Depress that button and release against spring tension. Let the display wake under the glass. A low chase camera inside the display rushes along a coastal road as a little red car turns through the bend. Move road markings faster near the bottom edge.
• Frames 36–77  Couple a left press of the D-pad to the car’s apex. Lean the outer camera in the same direction by just 3° and recover. A real window reflection moves independently across the cover glass.
• Frames 61–99  Rise into the complete workbench view. Lock the red car on the road, let a glint pick up the white TURBO print above the glass and hold the driver’s metal edge in secondary focus.
• Frames 100–120  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Keep the car inside the screen and the lettering fixed to the casing. Check for a duplicate horizon or moving mat grid. Optional tactile switch at 26 and a brief motor pitch rise. Compare the hold to the reference side by side. Inspect frames 21, 41, 64 and 99 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 120 frames, the 4-second duration and the still ending.

---

## 8. Terminal 04 (5s)
**Concept:** An empty office chair swivels aside to reveal a security feed. On the monitor, the very same desk is waiting.

Create “Terminal 04” as a finished 5-second, 16:9 animation in one continuous shot. An empty office chair swivels aside to reveal a security feed. On the monitor, the very same desk is waiting. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build a lonely workstation on teal carpet centred in a deep open office. Place a cream CRT, keyboard, twin drives, small dark cup, right drawer pedestal and cable on the left. A padded swivel chair on five casters fills the foreground. Repeat the square columns and broad bands of fluorescent light toward the upper right. Place the desk in the nearest band. The tube displays a monochrome security view of this same workstation. Feed it with a second camera, one recursion level only.

Prefer Blender Cycles with a short preview pass. Block the foreground occluder, subject, practical light sources and distant set in real depth. Model any surfaces the lens will reveal. Set plausible scale, roughness and contact shadows. Use motivated light, one continuous camera path and a controlled focal plane. Keep the blacks textured and highlights below clipping.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–46  Start just over the curved chair back, looking at an almost dark screen. Track sideways as the chair turns 17° on its own spindle, revealing the keyboard and the bottom of the tube. Wheels stay planted. Let the cord remain slack.
• Frames 25–75  Push close enough for a narrow scan band to unveil the grey desk image. Offset that feed by six frames, so its chair is still turning just after the real one stops. Keep the nested monitor dark.
• Frames 52–102  Retreat diagonally down the aisle as the chair slowly yaws back with friction. Allow the pillars to separate in perspective. Shift a single overhead light bank up to working brightness behind the desk.
• Frames 86–128  Ease into the three-quarter view with the chair left of the CRT. Frame the receding corridor over the desk’s right shoulder, with a dark pillar at the right edge. End with the nested view still visible.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check that the second camera cannot see its own live texture, the chair does not intersect the desk and scan lines survive export. Optional relay click at 35 with a short fluorescent rise. Compare the hold to the reference side by side. Inspect frames 29, 57, 89 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 9. The Surveyor (5s)
**Concept:** A glide past a brass telescope reveals a tabletop explorer. Three tiny flags mark the route as the explorer lowers his binoculars.

Create “The Surveyor” as a finished 5-second, 16:9 animation in one continuous shot. A glide past a brass telescope reveals a tabletop explorer. Three tiny flags mark the route as the explorer lowers his binoculars. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build a sunlit macro tabletop on dark timber. Centre a khaki surveyor miniature on a thin brass base over a creased contour map. Give him a brimmed hat, boots and binoculars. Stand three small teal pennants on needle shafts at different depths. A large polished brass spyglass lies diagonally in the near right foreground. Warm window bokeh behind, a long sharp-edged shadow toward the lower left.

Prefer Blender Cycles with a short preview pass. Block the foreground occluder, subject, practical light sources and distant set in real depth. Model any surfaces the lens will reveal. Set plausible scale, roughness and contact shadows. Use motivated light, one continuous camera path and a controlled focal plane. Keep the blacks textured and highlights below clipping.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–44  Open close to the black ocular end of the telescope. Track left along the raised brass collars. Drift through a stretched reflection and transfer focus to the nearest teal pennant. The lens barrel should clear the figure by parallax.
• Frames 17–74  Travel toward the miniature on a low arc as the three flags pivot upright from map-level hinges, tallest visible arc first. Their cloth follows the shafts with a short delay. Let a narrow shadow cross the route between them.
• Frames 42–101  Turn the miniature from a side bearing toward the viewer. Hinge the binoculars down from the eyes to the chest, elbows following. Keep the feet on their base. For a rigid model, rotate the complete plinth and keep the binoculars at chest height.
• Frames 78–128  Let the last pennant flutter once as the camera settles into a head-on macro with soft telescope foreground. Hold on the face and gold base. Preserve the long contact shadow.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Keep the map fixed, shadows all pointing away from the same window, binocular strap connected and flag count three. Optional brass scrape at 21 and pin tap at 58. Compare the hold to the reference side by side. Inspect frames 21, 47, 81 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 10. The Last Tape (5s)
**Concept:** A record key latches and twin spools move. A VU needle kicks as the camera climbs above a desk of evidence.

Create “The Last Tape” as a finished 5-second, 16:9 animation in one continuous shot. A record key latches and twin spools move. A VU needle kicks as the camera climbs above a desk of evidence. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build a black vintage cassette recorder set diagonally across typed pages. Preserve six mechanical keys, a recessed tape window, little red REC lamp and amber needle meter. Dress the edges with a brown folder lower left, looped black lead, loose tapes upper right, entangled tape ribbon and a worn photo lower right. Use a warm desk lamp with steep falloff and subtle edge wear. Keep the evidence print as supplied.

Prefer Blender Cycles with a short preview pass. Block the foreground occluder, subject, practical light sources and distant set in real depth. Model any surfaces the lens will reveal. Set plausible scale, roughness and contact shadows. Use motivated light, one continuous camera path and a controlled focal plane. Keep the blacks textured and highlights below clipping.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–45  Begin at key level with shallow focus. Track lengthwise along the chamfered keys. Drive the record and play mechanism down together with a short linked travel. Leave the keys latched and let the casing take a tiny contact vibration.
• Frames 20–72  Bring up the red lamp and warm the meter from behind its scale. Move focus past the cassette cover. Rotate both hubs in the feed direction, using equal tape speed and the radius of each pack to set angular speeds.
• Frames 47–102  Follow the tape path toward the meter. Give the needle two distinct attacks with a slower damped return as if a phrase just began. The lamp stays steady. A loose coil relaxes a few millimetres against the paper.
• Frames 75–128  Crane upward and rotate into the finished overhead diagonal. Carry a single soft reflection off the tape window and onto the exposed photo edge. Ease to a deliberate editorial freeze.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check reel direction, ribbon continuity, needle pivot and contact shadows. No hovering keys or hot red bloom. Optional latch at 24 and a short transport whir. Compare the hold to the reference side by side. Inspect frames 24, 52, 78 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---
