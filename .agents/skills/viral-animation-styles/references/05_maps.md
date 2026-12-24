# Style Playbook: Maps

**When to use:** Dark/editorial animated route maps, flight arcs, glowing splines, city pins, borders, camera banking & zoom
**Total Motion Blueprints:** 10

> **Adaptation Rule:** NEVER copy the example topic/text literally. Study the camera movement, lighting, layering, 30fps timing beats, and easing curves below, then build a 100% custom animation tailored to the **current video's exact spoken dialogue, names, locations, dates, and `REFERENCE_BIBLE.md` palette** using local Three.js / Headless Chrome CDP 3D / GiveMotion / Blender 5.3 (Eevee) at the user's chosen aspect ratio.

---

## 1. Eastern Mediterranean (4s)
**Concept:** Follow a yacht past Cyprus as the camera lifts to reveal Syria, outlined in gold.

Make a four-second, single-shot 3D documentary map animation called Eastern Mediterranean. The camera follows a miniature yacht across deep blue water, sweeps up past Cyprus and finds Syria. A gold line runs around the border as the country rises, a red locator lands, then two flag panels and the words “NEW LEADERSHIP” resolve over the landscape. Use my supplied map as the visual reference.

Production
Check for local Blender or a local Blender MCP first. Use a new scene, leave existing projects intact and write new filenames. Prefer Blender Cycles on the available GPU. A local WebGL renderer with mesh terrain, physical lights, shadows, depth of field and deterministic frame sampling is a fallback. Avoid paid APIs, AI video and cloud rendering. If I supply Atlas-Syria.blend, use the existing animated scene. The matching Atlas-Flight.wav begins on frame 1.

If building from scratch, treat the reference as art direction. Start with geographic polygons for the eastern Mediterranean. Project longitude and latitude around 38.45° E, 35.05° N, with x = 0.82 × (longitude − 38.45), y = latitude − 35.05 and north along positive Y. For a different destination, recenter and rescale. Use vetted boundaries, terrain data and a dated source for any factual news map. This example uses exaggerated relief, an oversized vessel and a symbolic pin. The caption is supplied creative copy.

Art direction
• Render a miniature relief atlas at an oblique angle. Build substantial topography along the mountains, a low river valley and a fine mottled ground surface. Use pine and moss greens with olive and dry amber terrain farther east. Add narrow blue paths along the Euphrates and Tigris. Keep the country and its river attached to one lift control. Include dark sidewalls and a continuous recessed base under the country.
• Start Syria level with the surrounding terrain. Place a fine, warm brass line near the ground. Run a second brighter travelling tip around the top bevel. Let the sidewall remain dark enough to show height. Limit bloom to bright edges. Use deep navy water, shallow turquoise shelves, short wind ripples, reflected sky and a slender ivory outline on Cyprus.
• Model a white motor yacht with a dark blue hull, two tiers of glazing, teak, guardrails, radar and antennae. Animate a tapering, turbulent foam wake. Keep its start attached to the stern. Move the vessel east-northeast south of Cyprus, from (−6.36, −1.75) to (−4.75, −1.09) over four seconds. Give it a restrained natural roll.
• Use a lacquered red 3D pin with a beveled teardrop silhouette and a round opening with a brass lining. Typeset “SYRIA” in widely spaced ivory capitals on the lifted land. Center two flag panels at the top with a fine diagonal cut between them. The left flag has red, white and black stripes and two green stars. The right has green, white and black stripes and three red stars. Beneath them, place “NEW LEADERSHIP” in white bold sans serif with two short gold rules. Keep this title steady relative to the frame.
• Shape the light with a low, warm sun, soft blue fill and a narrow specular reflection on the pin. Use gentle edge darkening and progressive focus falloff. Check contrast and the separation of the ship from the shore.

Motion at 30 fps
• Frames 1–15. Open behind and to the side of the yacht, the foamy wake leading the eye to Cyprus. Use a 35 mm lens, looking down about 22°. Begin the crane movement immediately, banking about 5°. Keep the yacht legible.
• Frames 15–44. Accelerate through a physical pullback and a smooth turn from northeast toward north. Pass over the water toward the coast. Transfer focus from the yacht to the rising country. Begin tracing at frame 27 and lifting at frame 31. Let the camera level out.
• Frames 44–65. Overlap the last part of the border trace with the lift and pin drop. The country peaks at 0.354 units on frame 55, then settles to 0.318. Turn the pin toward camera and land the tip on frame 54. Use two expanding hairline ripples, a small rebound and a second touch on frame 64. The name is readable as the pin lands.
• Frames 55–78. Bring the flags and heading together as the pin settles. Avoid covering the pin. Let the headline reach full size with only 3 percent overshoot.
• Frames 78–120. Keep a slow arc and subtle forward drift. Hold the country around 37 percent of frame width. Settle near a 37 mm lens, 44° downward angle and a 9° offset from north. Keep the yacht moving at lower left. Use a 144° shutter.

Sound and sign-off
Use a quiet stereo water wash moving to the left, a broad air pass through the climb, a rising shimmer tracking the border and a single short low impact with a metal tick at frame 54. No narration or music. Show me frame 95 and a motion test before the full render. Once approved, deliver 120 frames at native 3840 × 2160, 30 fps, a silent H.264 MP4, a MOV with sound, 48 kHz stereo WAV, a PNG and the editable scene. Check the first frame, coast crossing, country lift, title and last pose. Verify frame continuity and audio sync.

---

## 2. Iceland After Dark (5s)
**Concept:** A cyan line finds its way around Iceland’s fjords as a moving patch of moonlight reveals the ice caps.

Create “Iceland After Dark” as a finished 5-second, 16:9 animation in one continuous shot. A cyan line finds its way around Iceland’s fjords as a moving patch of moonlight reveals the ice caps. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Create a night relief of Iceland centred on near-black navy ocean. Very dark rough volcanic land, pale mint glacial caps highest in the southeast, a single narrow cyan coastline, and subtle seafloor ridges. Keep the Westfjords sharply indented. Use independent land displacement, coast spline, ice material mask and ocean plane. Leave the field entirely free of labels.

Register everything to one map coordinate system. Use a real camera and independently editable relief, paths, surface details and labels. Reproject attached graphics from their geographic anchors each frame. Preserve topology. Treat this as an illustrative graphic, and verify any nonfiction geography against supplied map data before claiming accuracy. Do not invent boundaries or labels.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–43  Start low along the dark northwest inlets, looking across ridges. Let a narrow luminous edge move through the fjords just ahead of the lens. Track the head on a smooth offset path so the camera need not dart around every inlet.
• Frames 19–85  Launch a second, dimmer front from the same starting point in the opposite direction. Rise while the two traces travel by perimeter distance. Briefly slow the nearer one around the eastern cuts. Leave a steady hairline in their wake.
• Frames 42–107  Cross a raking cold light over the central plateau toward the large southeast ice cap. Let only snow take the brighter fill. Pull the eye away from the moving outline as both tips meet along the south coast.
• Frames 76–128  Finish a shallow bank toward north-up and ease overhead. Expand one dim water ripple from the meeting point, losing it before the frame locks. Keep a full ocean margin.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Inspect fjord detail and the coast-to-land registration at both grazing and overhead angles. Keep the interior dark and ice highlights textured. Optional glassy closure at 84. Compare the hold to the reference side by side. Inspect frames 23, 47, 79 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 3. Signal Acquired (4s)
**Concept:** A reconnaissance camera sweeps across a harbour pier. Six amber brackets tighten around a rooftop and confirm the signal.

Create “Signal Acquired” as a finished 4-second, 16:9 animation in one continuous shot. A reconnaissance camera sweeps across a harbour pier. Six amber brackets tighten around a rooftop and confirm the signal. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Treat the overhead view of a warehouse pier, bridge and white storage tanks as a fictional control-room monitor. Desaturate the block textures to deep petrol, preserve the soft peripheral UI strips and oblique screen angle, lift only a few roof planes for parallax. At the centre use a fine amber hexagon around the target with a black tab to its left. Set “SIGNAL” in amber above “ACQUIRED” and “CAM 04” in pale grey. No new locations or identifiers.

Register everything to one map coordinate system. Use a real camera and independently editable relief, paths, surface details and labels. Reproject attached graphics from their geographic anchors each frame. Preserve topology. Treat this as an illustrative graphic, and verify any nonfiction geography against supplied map data before claiming accuracy. Do not invent boundaries or labels.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–35  Start tight above the bridge. Sweep diagonally across the water toward the warehouse roofs while the out-of-focus physical monitor edge drifts more quickly. Use a measured focus pull onto one roof edge ahead of the centre.
• Frames 15–54  Pull back a little as two opposing sets of amber segments skim in from opposite edges. Rotate each by 30° and close into a hexagon around the target. The camera coasts past centre by 2% of width and re-centres.
• Frames 37–79  Project the target’s true world point into the HUD each frame. Apply a two-stage tightening to the hexagon with one 3% rebound. A short scan moves across the roof only inside the shape. Let the black tab slide out to the left beneath it.
• Frames 61–99  Expose SIGNAL as the lock closes, then reveal ACQUIRED beneath it. Keep CAM 04 fixed at the top right. Ease to the original oblique crop with crisp centre and restrained edge blur.
• Frames 100–120  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Scrub the last camera correction. The hexagon must remain centred on one roof with no HUD drift. Optional low lock tones on frames 53 and 61. Compare the hold to the reference side by side. Inspect frames 19, 42, 64 and 99 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 120 frames, the 4-second duration and the still ending.

---

## 4. Australia (5s)
**Concept:** A field of light rises into the shape of Australia. A single pulse travels across the dots and lifts the country label.

Create “Australia” as a finished 5-second, 16:9 animation in one continuous shot. A field of light rises into the shape of Australia. A single pulse travels across the dots and lifts the country label. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build an oblique navy-blue digital atlas. Preserve the coastline and surrounding faint landforms. Fill Australia and separate Tasmania with a dense matrix of pale magenta points, trace a hot pink rim and place a bright interior node connected by a fine angled leader to “AUSTRALIA”. Keep the ocean grid blue and dim. Instance points from a clipped lattice and compute one signed-distance field from the outline.

Register everything to one map coordinate system. Use a real camera and independently editable relief, paths, surface details and labels. Reproject attached graphics from their geographic anchors each frame. Preserve topology. Treat this as an illustrative graphic, and verify any nonfiction geography against supplied map data before claiming accuracy. Do not invent boundaries or labels.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–44  Approach across the ocean grid from the southeast, with the closest nodes defocused. Pass over the first points of Tasmania as the lens tilts up to reveal the mainland beyond. Let two rows briefly catch the key light.
• Frames 16–81  Send one radial wave from the interior node. Within its narrow advancing band, lift each lattice point then settle it to the same plane. Lock normal brightness behind the wave. Never let the gap to Tasmania fill with land.
• Frames 45–99  As the wave hits the contour, ignite the rim in two opposing paths. Sweep the lens toward the north coast by 9° while rising. Snap into sharp geographic alignment at the cape and finish the island contour separately.
• Frames 71–127  Extend the leader from the fixed node, turn its elbow, then slide the name from behind the horizontal stroke. Ring the terminal dot once. Hitch the label to its projection as the camera eases into the reference angle.
• Frames 128–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Inspect the southern island, empty strait and label alignment. Filter the point field to prevent moiré in motion. Optional soft electronic sweep arriving at the coast at 70. Compare the hold to the reference side by side. Inspect frames 20, 50, 74 and 127 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 5. The Night Route (4s)
**Concept:** A navigation arrow takes the first bend while a faster amber trace scouts the streets ahead and plants the pin.

Create “The Night Route” as a finished 4-second, 16:9 animation in one continuous shot. A navigation arrow takes the first bend while a faster amber trace scouts the streets ahead and plants the pin. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Recreate the quiet graphite street grid and broad dark waterways, with an amber path zigzagging from lower left to upper right. White triangular traveller near the first quarter and white hollow destination pin at the end. Keep the left “TIME 12 min” and “DISTANCE 4.8 km” readouts and small map, search and settings icons low centre. Use a continuous route spline snapped to the source streets. Treat this as a sample trip.

Register everything to one map coordinate system. Use a real camera and independently editable relief, paths, surface details and labels. Reproject attached graphics from their geographic anchors each frame. Preserve topology. Treat this as an illustrative graphic, and verify any nonfiction geography against supplied map data before claiming accuracy. Do not invent boundaries or labels.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–33  Start close to the origin. Follow a white arrow through the first two turns from a shallow tilt. Rotate it on short arcs into the new street direction and shift the camera’s look-ahead toward the next junction.
• Frames 13–71  Detach a faster amber route preview from the arrow. Race it through the centre bends, drawing the path to the destination. Let the arrow slow and stop on its reference segment while the camera continues with the preview.
• Frames 40–83  Ease out in one rising sweep to include both ends. Socket the pin tip precisely into the last turn. Compress the hollow ring vertically at contact and let it recover once, with one soft pool of gold beneath.
• Frames 61–99  Bring the readouts from the left and lift the three controls out of the bottom frame together. Reduce the travelling light to a thin steady line with no lingering tail beyond the pin.
• Frames 100–120  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check pin placement and the triangle’s tangent. They represent different stages of the trip. Keep the label information constant and the route out of the river. Optional soft arrival at 72. Compare the hold to the reference side by side. Inspect frames 17, 45, 64 and 99 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 120 frames, the 4-second duration and the still ending.

---

## 6. Island Hop (5s)
**Concept:** A small plane banks over the island chain. A white itinerary connects four stops to a tiny lodge under a palm.

Create “Island Hop” as a finished 5-second, 16:9 animation in one continuous shot. A small plane banks over the island chain. A white itinerary connects four stops to a tiny lodge under a palm. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Make a charcoal travel board for the Hawaiian island chain. Use slender pale-green island profiles over a fine square grid with quiet diamond junctions. At lower right set a white airplane inside an ivory origin ring near the large island. At upper left place a tiny dimensional lodge and palm in a second ring. Join the two markers with the source’s ivory curve and four small pale waypoints. Treat the symbols as illustrative itinerary markers.

Register everything to one map coordinate system. Use a real camera and independently editable relief, paths, surface details and labels. Reproject attached graphics from their geographic anchors each frame. Preserve topology. Treat this as an illustrative graphic, and verify any nonfiction geography against supplied map data before claiming accuracy. Do not invent boundaries or labels.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–42  Begin at wing height with the aircraft on its marker. Rise and arc around its nose as it lifts slightly on the spot. Bank toward the upper left, cast a moving contact shadow, then return the plane to its ring as a small travelling light takes over.
• Frames 18–89  Lead that light along the exact curve toward the lodge. Trace a white line in its wake. At each of the four waypoints, depress the small disc into the board then release it once. Ease through the changing curvature without changing the endpoint positions.
• Frames 55–104  Widen over the island outlines while the far ring draws around the lodge site. Let the timber walls rise from their footprint. Slide both roof pitches together along the ridge as a little palm unfurls above them.
• Frames 78–128  Set down the roof, letting one frond catch up. Light the lodge face with a warm sweep from above and settle at the original diagonal angle. Leave both destination and origin legible.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Confirm the aircraft stays with the lower-right ring and all four route dots sit exactly on the curve. Optional rising taps on the four contacts. Compare the hold to the reference side by side. Inspect frames 22, 60, 81 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 7. New Zealand (5s)
**Concept:** A low camera crosses violet mountain ridges. As it rises, the two islands of Aotearoa cast separate shadows on white.

Create “New Zealand” as a finished 5-second, 16:9 animation in one continuous shot. A low camera crosses violet mountain ridges. As it rises, the two islands of Aotearoa cast separate shadows on white. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Design a gallery-white plinth with deep indigo relief of New Zealand to the right. Leave the upper left wide and clear for thin black “NEW ZEALAND” above the smaller “AOTEAROA”. Keep both principal islands separated, the smaller southern island and the source’s northeast diagonal. Use sculpted mountain closures, a subtle navy bevel and soft lavender-grey shadows cast down and right.

Register everything to one map coordinate system. Use a real camera and independently editable relief, paths, surface details and labels. Reproject attached graphics from their geographic anchors each frame. Preserve topology. Treat this as an illustrative graphic, and verify any nonfiction geography against supplied map data before claiming accuracy. Do not invent boundaries or labels.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–45  Look along the high ridge of the South Island from a near-parallel angle. Fly northeast on a low rail while a strip of cool side light picks out the crests. Avoid touching the terrain with the near clip plane.
• Frames 19–78  As the lens approaches the strait, lift both island meshes from shallow recesses with a rolling delay from south to north. Allow shadows to lengthen in response. Keep coastlines locked horizontally and let the strait pass under the camera.
• Frames 53–103  Rise rapidly into a three-quarter overview, curving left to put both islands on the right. Uncover the first word of the heading as its nearest ridge clears the title area. Expand the tracking gently into its final spacing.
• Frames 80–127  Settle the land to its final plinth height. Let AOTEAROA slide into its baseline under the settled heading. Lower the fill a touch to retain the smallest folds of violet rock.
• Frames 128–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check water gaps and offshore pieces at the highest camera position. Preserve thin type, no noisy shadows or clipped white. Optional low stone lift at 42. Compare the hold to the reference side by side. Inspect frames 23, 58, 83 and 127 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---

## 8. North Atlantic (6s)
**Concept:** A low-pressure centre pulls the eye across the North Atlantic. Short wind trails bend into the nested contours as the chart widens.

Create “North Atlantic” as a finished 6-second, 16:9 animation in one continuous shot. A low-pressure centre pulls the eye across the North Atlantic. Short wind trails bend into the nested contours as the chart widens. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Recreate the monochrome North Atlantic weather plate. Charcoal ocean, pale Greenland upper left, Iceland above centre and the eastern land edge at right. Match fine white pressure curves winding around a white central disc with black “L”, very thin widely spaced “NORTH ATLANTIC” below, tiny island labels, sparse light tracers and a translucent cloud fringe. Use this as an illustrative weather graphic, with no live forecast claims.

Register everything to one map coordinate system. Use a real camera and independently editable relief, paths, surface details and labels. Reproject attached graphics from their geographic anchors each frame. Preserve topology. Treat this as an illustrative graphic, and verify any nonfiction geography against supplied map data before claiming accuracy. Do not invent boundaries or labels.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–55  Begin near the southern edge of Greenland. Slide diagonally southeast, moving a shallow cloud layer faster than the registered map. Reveal the first broad contours through gaps in the cloud. Keep the shoreline stable behind them.
• Frames 21–99  Let progressively tighter pressure lines draw around the same centre, following their actual shapes. Move a scattering of short tracers counterclockwise along the curves with a slight inward component. Increase their apparent speed near the centre and taper their tails.
• Frames 61–127  Arc 6° toward the low, then lift into a north-up survey view. Contract one light ring into the central white marker as “L” resolves. Allow the nearest tracer group to pass behind the disc.
• Frames 100–157  Bring the widely spaced ocean name up through a narrow bottom mask. Ease the cloud edge away from Iceland and let remaining tracers shorten to the source’s points. Settle the camera without rotating the weather chart.
• Frames 158–180  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check that pressure curves never cross and remain visible after encoding. Keep the low offset from the name. Optional filtered wind tightening at frame 90. Compare the hold to the reference side by side. Inspect frames 25, 66, 103 and 157 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 180 frames, the 6-second duration and the still ending.

---

## 9. Paris In Relief (6s)
**Concept:** A paper map unfolds into a miniature Paris. Bridges meet above the river as the camera passes through the tower’s legs.

Create “Paris In Relief” as a finished 6-second, 16:9 animation in one continuous shot. A paper map unfolds into a miniature Paris. Bridges meet above the river as the camera passes through the tower’s legs. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build a travel-book diorama rising from a pale green map centred on France. Match the source’s raised square of Paris, blue river, stone quays, arched bridges, tree-lined avenues, cream apartment blocks with mansard roofs and a detailed iron Eiffel Tower. Retain the surrounding “FRANCE”, “ENGLISH CHANNEL” and “BELGIUM” map type. The city is an enlarged inset, with a soft contact shadow along its boundary.

Register everything to one map coordinate system. Use a real camera and independently editable relief, paths, surface details and labels. Reproject attached graphics from their geographic anchors each frame. Preserve topology. Treat this as an illustrative graphic, and verify any nonfiction geography against supplied map data before claiming accuracy. Do not invent boundaries or labels.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–51  Start just above the printed map edge. A blue channel gains depth as the miniature base rises a few millimetres. Move forward over a sliding quay edge. Let sections of embankment lock together alongside the river.
• Frames 21–91  Raise adjacent buildings by block with their rooflines already attached. Send two bridge halves in along shared arches, seating their keystones before a tiny boat glides underneath. Let tree crowns follow the blocks by several frames. Keep the tower already constructed.
• Frames 59–122  Pass on a clear rail between two iron legs, aiming through the open lower arch. Tilt upward as the nearest lattice wipes one edge of frame. Pull away in an ascending curve over the next street, keeping the tower in view on the inside of the turn.
• Frames 102–158  Settle at an elevated three-quarter angle. Catch the departing boat and its short wake as the outer map labels reappear. Let afternoon light skim the roofs and leave the landmark fully framed.
• Frames 159–180  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check tower camera clearance with a path preview. If too tight, skim beside the near leg. Verify all bridge spans and water continuity. Optional interlocking stone sounds at 72. Compare the hold to the reference side by side. Inspect frames 25, 64, 105 and 158 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 180 frames, the 6-second duration and the still ending.

---

## 10. The Italian Peninsula (5s)
**Concept:** Italy rises in brushed gold from a dark atlas. A grazing light moves from the Alps to Sicily as the camera climbs.

Create “The Italian Peninsula” as a finished 5-second, 16:9 animation in one continuous shot. Italy rises in brushed gold from a dark atlas. A grazing light moves from the Alps to Sicily as the camera climbs. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build a bronze-black atlas with a raised gold Italian peninsula, Sicily, Sardinia and separate surrounding offshore shapes. Distinguish neighbouring territory through finish. Preserve ridged Alps and Apennines, crisp bevels, recessed seas and subdued engraved boundaries. Set “FRANCE” left, “AUSTRIA” high and “ADRIATIC SEA” parallel to the water in restrained spaced serif. Warm key high right, soft negative fill near camera.

Register everything to one map coordinate system. Use a real camera and independently editable relief, paths, surface details and labels. Reproject attached graphics from their geographic anchors each frame. Preserve topology. Treat this as an illustrative graphic, and verify any nonfiction geography against supplied map data before claiming accuracy. Do not invent boundaries or labels.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–43  Open nearly level with the northern relief. Travel southeast as a narrow softbox stripe catches the Alps. Let the height of the terrain break up the highlight naturally. Keep the base map still.
• Frames 16–83  Lift the entire peninsula vertically from its dark cutout like a precision die. Drift along the ridge toward the toe as the sidewalls emerge. Use a single short mechanical ease into the stop, without making the land flex.
• Frames 48–103  Follow the specular edge around the toe. Let Sicily and Sardinia rise from their own registered sockets in close succession, with shorter travel and discrete occlusion shadows. Bring up the small islands together with their nearest parent group.
• Frames 76–128  Ascend and yaw back to the source’s warm oblique view. A broad light moves across the engraved labels and clears the Adriatic before the hold. Keep coastline texture in the brightest metal.
• Frames 129–150  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Inspect the strait, distinct offshore outlines and the relief’s thin coastal gaps. No merged islands, invented flags or liquid-metal distortion. Optional muted metal seating at frames 77 and 94. Compare the hold to the reference side by side. Inspect frames 20, 53, 79 and 128 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 150 frames, the 5-second duration and the still ending.

---
