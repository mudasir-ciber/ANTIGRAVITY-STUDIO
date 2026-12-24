# Style Playbook: 2D Storytelling

**When to use:** Illustrated 2D cinematic scenes, atmospheric weather, layered parallax storytelling
**Total Motion Blueprints:** 10

> **Adaptation Rule:** NEVER copy the example topic/text literally. Study the camera movement, lighting, layering, 30fps timing beats, and easing curves below, then build a 100% custom animation tailored to the **current video's exact spoken dialogue, names, locations, dates, and `REFERENCE_BIBLE.md` palette** using local Three.js / Headless Chrome CDP 3D / GiveMotion / Blender 5.3 (Eevee) at the user's chosen aspect ratio.

---

## 1. Signal in the Rain (4s)
**Concept:** A neon projection blinks and lowers her finger. A pulse of light travels through the rain toward a lone figure.

Animate my uploaded neon illustration as a four-second, single-shot 2D scene titled “Signal in the Rain”. The giant projected woman notices the small man on the wet walkway. She blinks, lowers her index finger and sends a brief pulse of light across the rain. He stays still. Preserve the space between them. There are no cars, no dialogue and no captions.

Use the supplied image as the actual source artwork. If it is missing, ask me to attach it. Keep the faces, anatomy, clothes, color palette, contours and printed halftone texture consistent. This is a local multiplane 2D animation. Build editable timed layers with native code, using Core Graphics on a Mac or equivalent high-quality vector and bitmap compositing. Blender's video sequencer can handle final encoding. Avoid AI video, external paid services and regenerating the frame. Preserve my original files.

Inspect the full-resolution art before drawing any masks. The reference for this pilot is 5504 × 3072. Fit all paths and pivots to the actual drawing. For the matching artwork, the near eye is around (2100, 900), the two index pivots are (2944, 1924) and (3192, 1914), and the tip is near (3476, 1914), measured from the top left. Use the included native project if supplied. For other artwork, trace the matching shapes again. Inspect each moving boundary at full resolution.

Build the depth before animating the gesture
• Trace the woman, the front lock of hair, her forearm and hand, the man, the deck, the overhead trusses, the front gantry and the railings separately. Keep the face rigid and use the wrist and hair roots as registration points. Extend the city behind every exposed edge using matching shapes, colors, grain and windows. Remove any duplicate silhouettes.
• Use one camera for all layers. Use the woman as the reference distance of 1.0. Place the sky at 3.9, three tower groups at 2.67, 1.89 and 1.34, rear supports at 1.44 and 1.14, hair at 0.943, her hand at 0.826 and the front gantry at 0.817. Project lateral travel by inverse distance. During the pullback let the fingertip cross the towers, the far skyline drift slowly and the close railing sweep fastest. Verify the perspective at the opening, the widest point and the finish.
• Project the rail posts along a receding line and connect the upper beam between its moving supports. Keep the neon fixed to its beam. Let foreground elements occlude the skyline naturally. Inspect for holes behind the posts, shifting feet, doubled contours and detached hair.

Camera and timing at 30 fps
• Begin already moving, with both her eye and his face visible. Frame about 68 percent of the artwork width, centered near (2980, 1595), rolled roughly 2.5 degrees counterclockwise. Ease out to a wide view that reveals the wet walkway. Keep his shoes planted on the wet deck. Preserve this camera path throughout the depth pass. Level the frame as you widen.
• At frames 19 and 23, the overhead pink light briefly dips. Use local light spill, never full-frame flashes.
• Frames 30–41. Draw one coordinated blink. The near upper lash closes along the natural eye curve by frame 34. The far lashes follow with a smaller movement. Hold briefly, then reopen smoothly. Preserve the brow, cheek dots and eye shape. Let the catchlight return.
• Frames 38–72. While easing to the wide view, lower the extended finger from a slightly raised starting pose. Rotate around two joints, weighting each transition smoothly and letting the fingertip follow a fraction later. Keep the thumb, palm and other fingers fixed relative to the forearm. Reveal the extended skyline behind the moving finger. Preserve the print on the skin and the rim light. Check for seams throughout the motion.
• Frame 70. At the bottom of the gesture, a small hot pink-white glint blooms at the tip with a narrow horizontal reflection. The pink neon answers and light catches his coat and the wet ground. Let the finger rebound slightly and settle. Leave the gap between the figures visible.
• Through frame 120, ease back in toward the eye line and fingertip. Finish with a quiet hold in the character action while the camera and weather keep moving.

Render fine diagonal rain at three depths. Vary speed, brightness and streak length with distance. Animate faint puddle ripples, distant pin lights and a few soft bands of projection light moving across the hair. Keep the darker negative space around the man. Add an original stereo mix of rain, distant low electrical ambience, two short relay clicks and a restrained resonant tone synced to the glint. Keep space for a voice-over.

Deliver a 1920 × 1080 motion test with sound and a 3840 × 2160 frame at the light cue for review. After approval, render directly from the source at 3840 × 2160, 30 fps, 120 frames. Export a MOV with 48 kHz stereo sound, a silent H.264 MP4, a separate WAV and editable project files. Reopen the results, check continuous timing, and inspect the eye, finger, skyline and bridge edges at the closest framing.

---

## 2. The Star Chart (5s)
**Concept:** A moving moon slips behind the portrait and catches the brass rim on its way out.

Animate this attachment in a fresh Blender scene. 5s, 16:9, 30 fps. Keep the painted textures. Separate depth layers and repair hidden edges.

Separate the chalkboard, orbit, walnut plaque, brass oval and portrait. Start close to the lower-left moon. Truck right and ease back as it follows the chalk ellipse behind the solid frame. Let the far moons drift more slowly. As the moon emerges above, carry one warm reflection along the bevel and rack focus to Eliza’s eyes. Settle the two lines of the nameplate on that light cue. Keep her portrait still, the orbit continuous and the handwritten notes fixed to the board.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 3. Greywater (4s)
**Concept:** At 5 AM, Rudolph Messenger crosses a rain-soaked ferry landing toward a glowing phone booth. An operator tells the story one line at a time.

Create “Greywater” in a fresh local Blender scene. One continuous 4-second shot, 16:9, 30 fps. Match my attached still at the end. Use a 640 × 360 pixel-art grid and nearest-neighbour sampling. Keep the rain-dark blues, red FERRY neon and cold light of the PHONE booth.

Separate the mountains, fog, ferry building, booth, wet pavement and foreground cables into depth planes. Repair the hidden scenery. Track gently right with Rudolph from frame 1, letting the near poles slide faster than the hills. Ease to rest as he reaches the booth.

Frames 1–94. Walk him from beneath the ferry sign to the phone. Animate a side-on sprite cycle with planted heels, a swinging coat hem and a reflection broken by raindrops. Shorten his last step. Let blue light catch the brim of his hat as he raises the receiver to his ear. Keep fine rain and mist moving independently.

Pin the operator panel to the screen. Start with “In 1968,” visible. Type the rest over the first two seconds in crisp pixel lettering, matching the two lines exactly:
In 1968, Rudolph Messenger walked
up to that phone booth at 5 AM.
Set “5 AM.” in amber. Blink the operator once, pulse her tiny waveform with the letters, then reveal the small downward arrow. Keep the last 12 frames easy to read.

Check for foot sliding, shimmering edges and spelling. Deliver a silent 720p preview and packed .blend before the 4K master. If Blender is unavailable, provide runnable local source. No AI video.

---

## 4. The Last Cinema (5s)
**Concept:** A gust parts the grass just as the ORBIT CINEMA sign finds its power.

Animate this attachment in a fresh Blender scene. 5s, 16:9, 30 fps. Keep the painted textures. Separate depth layers and repair hidden edges.

Begin just below the grass tips. A travelling gust bends three staggered rows of blades from left to right. Rise through the opening, gliding toward the building’s near corner as focus moves to the sign. Rebuild the three bars and ORBIT CINEMA as separate amber tubes. Let the bars strike in quick succession, then the wordmark catch with one brief voltage dip. Spill warm light across the ribbed siding. Brake the camera while the nearest grass springs back and distant clouds barely drift.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 5. The First Flight (4s)
**Concept:** We skim the hangar wall and clear the roofline to reveal the chapter title.

Animate this attachment in a fresh Blender scene. 4s, 16:9, 30 fps. Keep the painted textures. Separate depth layers and repair hidden edges.

Model shallow corrugations, mounted cream letters and the roof lamps. Start grazing the face of the first A, moving quickly up the wall. Arc out to reveal AERON with physical shadows sliding over the ribs. Time a narrow aircraft shadow to race across the wall as the camera clears the roof. Use that edge to uncover THE FIRST FLIGHT from below the roofline. Give the orange chapter strip a short sideways snap and a tiny recoil. Finish square to the sign with the sun just kissing its right edge.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 6. The Last Broadcast (5s)
**Concept:** The clock ticks over and a warm signal travels from the dial to the listener.

Animate this attachment in a fresh Blender scene. 5s, 16:9, 30 fps. Keep the painted textures. Separate depth layers and repair hidden edges.

Start with the glowing radio dial sharp and the listener’s shoulder soft. Slide from the dial into the central aisle of the composition, letting the metal microphone pass close across lens. Move a fine tuning needle past its mark and ease it back. On lock, brighten the dial and carry the reflection across the headphone rim. The listener leans in a few millimetres as the clock hand ticks one detent. Rack to the headphones and settle under the circle of light. Keep the desk and background quiet.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 7. Four Tickets (4s)
**Concept:** Four paper tickets feed into the ring and a silver token lands on the beat.

Animate this attachment in a fresh Blender scene. 4s, 16:9, 30 fps. Keep the painted textures. Separate depth layers and repair hidden edges.

Build four punched paper tickets, a printed red disc and a bevelled silver token with a recessed crescent. Start overhead as the disc winds back slightly and turns a quarter revolution. Feed the tickets along its radius at four-frame intervals, overlap their braking and let the perforated ends flex once. As the last ticket engages, spin the token down from edge-on to flat with a short contact wobble. Follow it in with a small axial move. Reveal the two chalk arrows along their curves, exposing the exact exchange labels as they arrive.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 8. Chasing Light (5s)
**Concept:** A baby elephant reaches up to a boy and their giant shadows nearly touch.

Animate this attachment in a fresh Blender scene. 5s, 16:9, 30 fps. Keep the painted textures. Separate depth layers and repair hidden edges.

Separate the projector, boy, calf and wall. Build matching shadow silhouettes driven by the same joint controls as the foreground figures. Track gently right through the blue beam as the boy shifts weight onto his planted hand and bows his head. The calf lifts its trunk in a delayed curl from base to tip. Let the enlarged shadows almost meet before the real silhouettes do. Add one small ear follow-through and a breath of dust inside the cone. Settle on the tiny blue gap between them. Pin both sets of feet and the boy’s fingers.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 9. A Wall of Ice (5s)
**Concept:** A rack focus across an old room brings the ice photograph into sharp relief.

Animate this attachment in a fresh Blender scene. 5s, 16:9, 30 fps. Keep the painted textures. Separate depth layers and repair hidden edges.

Build the plaster wall, three shallow wood frames and reflections on their glass. Separate the dried flowers, coat and finely matted braid. Begin just behind the flowers, then slide right and slightly forward over the shoulder. Shift focus from the ship to the lower-right ice photograph as her head inclines a few degrees that way. Let the braid settle a beat later against the collar. A cool window reflection clears the glass to reveal the glacier. Keep all three prints still and retain fine flyaway hair without a cutout halo.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 10. Catch Vera (4s)
**Concept:** A racing headline brakes behind Vera as her helmet catches the last light.

Animate this attachment in a fresh Blender scene. 4s, 16:9, 30 fps. Keep the painted textures. Separate depth layers and repair hidden edges.

Separate the pit lane, stacks of tyres, rider, helmet and type. Start tight on the orange helmet. Track briskly left and out along the garage perspective, pulling the foreground tyres past lens faster than the far bays. Sweep CATCH VERA in from the left behind her head, compress its tracking slightly under braking, then settle to the reference spacing. Lock the smaller NOBODY COULD strip on the rebound. Finish with a single glint rolling off the helmet. Preserve the orange duotone edges and keep the rider’s hands firmly on the helmet.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---
