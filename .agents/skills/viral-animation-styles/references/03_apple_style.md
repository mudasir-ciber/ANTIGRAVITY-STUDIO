# Style Playbook: Apple Style

**When to use:** Sleek frosted glass switches, clean timers, product UI reveals, tactile spring physics
**Total Motion Blueprints:** 10

> **Adaptation Rule:** NEVER copy the example topic/text literally. Study the camera movement, lighting, layering, 30fps timing beats, and easing curves below, then build a 100% custom animation tailored to the **current video's exact spoken dialogue, names, locations, dates, and `REFERENCE_BIBLE.md` palette** using local Three.js / Headless Chrome CDP 3D / GiveMotion / Blender 5.3 (Eevee) at the user's chosen aspect ratio.

---

## 1. Time to Work (3s)
**Concept:** A phone spins into place as a glass widget springs forward and two soft waves spread behind it.

Create “Time to Work”, a three-second Apple-style product animation in one continuous shot. Choreograph a single coordinated reveal. As a 3D phone spins up into a violet studio, a round clock springs out from the moving screen and opens into a floating glass widget. Two waves expand behind the phone during that same move. The checkmark confirms the action as the waves coast to rest. Deliver the finished animation and editable source.

Work locally. Check for an accessible Blender installation or connected local Blender MCP. Use a new scene, preserve open work and save to a fresh file. If the animated Time-to-Work-Fast.blend is supplied, work from a copy and retain its materials, curves, camera and timing. If using an earlier six-second scene, retime each track independently to the cues below. Otherwise build from the specifications below. If Blender is unavailable, use local WebGL with real geometry, shaders and deterministic frame stepping. Do not buy credits, use a cloud renderer or generate AI video.

Compose the final frame first
• Treat any supplied purple phone reference as the target for framing, color and typography. Rebuild the layers independently. Place a centered, front-facing iPhone with its top 12% below the top edge and its bottom cropped out. Make it 43% of frame width. Use a long lens. Resolve the curved corners, metal rim, side buttons, narrow black bezel, speaker and black camera island with one small blue lens reflection.
• Create a dark plum studio with a diffuse violet halo high behind the phone. The display falls from luminous pink lilac at the top through saturated violet into deep aubergine. Let a narrow softbox reflection travel along the side rail as the device rotates.
• Float a lavender glass capsule across the display, centered at 54% frame height. Its width is 54% of the frame and its height 25%. Give it a convex lip, soft frosted transmission, a dark central tint and fine lavender edge reflections. Let the phone subtly affect the brightness through the glass. Add a faint shadow on the screen and a fine line of reflected light underneath.
• Set “Time to Work” in bold white modern sans serif, with a smaller pale “On” underneath. Set the lettering as crisp vector outlines. Mount a violet clock on the left, three tiny dots on the right, and a separate glass confirmation button centered below at 78% frame height. Finish with a lilac checkmark with rounded stroke caps. No other text.

Animate these overlapping tracks on ONE 30 fps timeline. Frame numbers are absolute. At frame 24, the phone must still be turning, the glass must be opening and both waves must be spreading.

• Phone, frames 1–50. Lift it quickly from below, showing the metal rail at about 50° of yaw. Pass through 23° around frame 21. Ease almost square by frame 36, then settle. Carry a slim reflection across the rim.
• Waves, frames 1–65. Launch the first circular pulse behind the moving phone and follow about six frames later with a second. Their edges should emerge from behind the phone around frames 15 and 21. Decelerate to final radii of 37% and 30% of the frame width. Keep them translucent with fine edges.
• Widget, frames 9–45. Pop a small circular glass clock forward from the tilted screen. Rotate its hands toward nine o’clock. Starting at frame 20, extend only the middle of the glass with a shape key and slide the clock into the left end. Keep both ends round and the shading attached. Overshoot the target width by about 4% near frame 34. Settle with a single small rebound.
• Title and controls, frames 28–60. Lift and fade in the whole title during expansion. Bring in three dots two frames apart from frame 31 as the confirmation button rises. Compress the button on frame 45 and release. Lift the title to make room for “On”. Draw the short check stroke followed by the longer stroke, completing it on frame 53.
• Finish, frames 32–90. Sweep one subtle glint along the glass rim from right to left as the other elements settle. End the glint at frame 69. Hold frames 70–90 completely still. Keep the camera steady.

Review the final frame before a full render if the look has not already been approved. Inspect the phone edge mid-turn, the glass silhouette at half extension, the title during the bounce and the checkmark at contact. Repair any clipping, flicker or stretched type.

Export a clean 3840 × 2160 H.264 MP4, a MOV with sound, a separate 48 kHz stereo WAV and the editable project. Design a soft lift, a glass pop near frame 33, a tiny press at frame 45 and two confirmation notes around frames 48 and 53 with a fading tail. Omit music and narration. Reopen the exports and verify three seconds, 90 continuous frames, the final hold and audio sync.

---

## 2. Focus Timer (3s)
**Concept:** A 25-minute preset stretches into a running timer. The mint ring winds into sync with the clock.

Create “Focus Timer” as a finished 3-second, 16:9 animation in one continuous shot. A 25-minute preset stretches into a running timer. The mint ring winds into sync with the clock. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Construct a low black rounded timer with a mint control inset on a cool grey backdrop. Place “5 min”, “15 min” and selected “25 min” above. White label “Focus”, tabular “18:45”, grey Stop key at left, black circular pause button and round-ended mint arc at right. Match the narrow home indicator below. Keep 25% of the full ring empty at top right.

Treat the interface like a real product. Model the bevels and recesses that catch light, space icon and type planes independently and clip content to each control. Use a long product lens, continuous corner radii and broad softbox reflections where material warrants them. Keep interface text sharp through the move. Preserve the clean negative space.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–24  Begin above the presets with a small yaw. Sweep the translucent selection surface under 5, 15 and 25. Brake beneath 25 as the black timer rises from its lower edge, its corners catching two fine highlights.
• Frames 8–39  Straighten and ease out with the rising chassis. Let the mint inset come forward from its recess and widen the panel to the left, exposing the type without stretching it. Settle the inset 2% back after contact.
• Frames 15–54  Wind the progress arc from twelve o’clock counterclockwise to exactly three quarters of a turn. Draw a highlight along its rounded tip. The pause bars rise behind the central black disc mask while the Stop key slides home.
• Frames 27–69  Hold the digits at 18:46 for thirty frames, then roll the final 6 upward into 5 through a tight mask over six frames. Time the small release of the selected key to the rollover. Finish on a locked frontal view.
• Frames 70–90  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Confirm 18:45 corresponds to 75% of 25 minutes. Treat the ending hold as a freeze. Optional press on 19 and one soft digital tick on 57. Compare the hold to the reference side by side. Inspect frames 12, 20, 30 and 69 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 90 frames, the 3-second duration and the still ending.

---

## 3. The Studio Bundle (4s)
**Concept:** Three creative tools fan out from a black film card. A passing highlight wakes the microphone, camera and storage cloud.

Create “The Studio Bundle” as a finished 4-second, 16:9 animation in one continuous shot. Three creative tools fan out from a black film card. A passing highlight wakes the microphone, camera and storage cloud. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Keep a pure white product stage. Place the Forma wordmark, bold “The studio bundle.” and “For independent creators.” above three softly rounded, equally sized upright cards. Vermilion Audio with a singer and mic, black Film with an operator at a camera, violet Storage with a dimensional cloud and small files. Add a black “Try it free” pill and “One plan. Three creative tools.” below. Inset media and use independent front labels.

Treat the interface like a real product. Model the bevels and recesses that catch light, space icon and type planes independently and clip content to each control. Use a long product lens, continuous corner radii and broad softbox reflections where material warrants them. Keep interface text sharp through the move. Preserve the clean negative space.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–36  Start at a three-quarter view of a tightly offset stack, Film in front. Orbit toward the centre as the camera operator card lifts. Catch the microphone grille and violet edge on opposite sides before the full cards are visible.
• Frames 11–61  Fan both side cards out from behind Film. Give them mirrored paths with a three-frame offset and a 6° outer cant. Separate in depth before translating. Settle their outside edges with one small rebound. Uncover the headline during the spread.
• Frames 30–80  Sweep a narrow studio reflection from the mic to the camera lens. As it reaches Storage, lift the cloud slightly out of the panel and pull the little files around its back in a half orbit. Return them to their source positions.
• Frames 61–99  Move to a square pack shot. Unmask the three names under the media together as a central shadow resolves into the CTA pill, then let its baseline relax into alignment.
• Frames 100–120  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Keep cards equally sized and hands and singer still within their photos. Files must occlude correctly behind the cloud. Optional soft stacked clicks on 49 and 52. Compare the hold to the reference side by side. Inspect frames 15, 35, 64 and 99 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 120 frames, the 4-second duration and the still ending.

---

## 4. Hold to Confirm (4s)
**Concept:** A violet coin turns into place as the amount rolls up. The glass button presses in and sends light around the rim.

Rebuild the attached transfer card in Blender as separate glass, type and icon layers. One silent shot, 4s, 16:9, 30 fps.

Start tight on the violet coin turning from its edge. Follow its reflection along the bevel as the camera arcs back to a straight-on view. During the move, unmask the recipient and roll the amount into $12,450.80 using clipped digit columns. Keep the decimal fixed. Let 4.82 ETH and the fee rows settle just behind it. At 2.5s depress “Hold to confirm” over four frames. Send a purple light along its rim, release with one small rebound, then hold the exact reference for half a second. Keep the original copy sharp. No success screen.

Use hand-keyed easing. No AI video. Deliver a packed .blend and 720p preview before 4K.

---

## 5. Listening Streak (3s)
**Concept:** A progress bar races to 45 minutes and lights Thursday. The note gives a short, weighted bounce as the streak reaches 28.

Create “Listening Streak” as a finished 3-second, 16:9 animation in one continuous shot. A progress bar races to 45 minutes and lights Thursday. The note gives a short, weighted bounce as the streak reaches 28. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Build a very dark device entering from the lower edge against burgundy-black. Give the glass inset a restrained reflection, left tile a luminous lavender note, “28 days” and “Listening streak”. Set “45 / 60 min” over a white progress bar, Mon through Sun below in circular wells. Mon through Thu receive violet checks. Preserve the cropped body below frame.

Treat the interface like a real product. Model the bevels and recesses that catch light, space icon and type planes independently and clip content to each control. Use a long product lens, continuous corner radii and broad softbox reflections where material warrants them. Keep interface text sharp through the move. Preserve the clean negative space.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–27  Move over the curved top rail as the screen rises into focus at 15° yaw. Use a long lens. Let the highlight turn the corner to reveal the dark inset and the first two checks already recessed in it.
• Frames 8–46  Accelerate the display from 30 to 45 minutes while the luminous end of the white bar travels from half to three quarters. Pin the left cap and derive the type and width from one value. Ease the camera toward the centre.
• Frames 20–57  A light impulse travels under the wells. Wednesday seals first, Thursday follows as the fill finishes. Draw each check in two connected strokes. Transfer a short downward compression into the note’s tile, then lift the note alone with a 5° rotation.
• Frames 43–69  Resolve 27 to 28 with a masked units wheel, landing during the note’s rebound. Let the purple bloom fall away from the letterforms, holding only the soft edge light in the final crop.
• Frames 70–90  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Leave Friday to Sunday unfilled and preserve “45 / 60 min”. No white clipping on the progress bar. Optional two short pitched ticks at 32 and 46. Compare the hold to the reference side by side. Inspect frames 12, 25, 46 and 69 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 90 frames, the 3-second duration and the still ending.

---

## 6. Motion Suite (4s)
**Concept:** A ribbon of ten tools folds into a grid. A ripple travels through the icons, cutting, drawing and mixing as it goes.

Create “Motion Suite” as a finished 4-second, 16:9 animation in one continuous shot. A ribbon of ten tools folds into a grid. A ripple travels through the icons, cutting, drawing and mixing as it goes. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Reconstruct a black stage, white crossed-orbit mark and “Motion Suite”. Arrange two rows of five rounded graphite tiles. Top row Cut purple blade, Sound blue waveform, Layers red stack, Titles cyan T, Draw orange brush. Bottom row Levels green meters, Curve teal Bézier, Keys pink gem, Warp yellow spiral, Mix turquoise sliders. Use correct labels in white below. Make every glyph a distinct relief piece.

Treat the interface like a real product. Model the bevels and recesses that catch light, space icon and type planes independently and clip content to each control. Use a long product lens, continuous corner radii and broad softbox reflections where material warrants them. Keep interface text sharp through the move. Preserve the clean negative space.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–37  Look along the row from the left. Slide the camera back on an arc as a folded bank of tiles opens like two linked keyboards. Hinge each row around the inner seam. The front faces should already be visible by frame 20.
• Frames 12–57  Run a small travelling tilt diagonally through the tile bodies, separated by 3 frames per column. As they turn, the blade finishes a line, one wave passes through Sound and the red plates slide apart then stack. Let the T lift and the brush pivot on its tip.
• Frames 33–76  Echo the energy below. Meter bars crest once, the control handle traces its curve, a reflection crosses the gem, the spiral winds 18° and the faders settle at three heights. Keep all changes inside the tiles.
• Frames 56–99  Ease head-on. Draw the two orbital strokes so they pass alternately above and behind each other. Release the title from their right edge as the labels complete a short upward reveal together.
• Frames 100–120  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Confirm ten unique tools with no clipped labels, extra logos or tile collisions. Optional soft two-note pulse at 32 and 58. Compare the hold to the reference side by side. Inspect frames 16, 38, 59 and 99 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 120 frames, the 4-second duration and the still ending.

---

## 7. Made in Frame (3s)
**Concept:** A lens selects Video from a scrolling stack. Its play symbol catches up a beat later as the words snap into focus.

Create “Made in Frame” as a finished 3-second, 16:9 animation in one continuous shot. A lens selects Video from a scrolling stack. Its play symbol catches up a beat later as the words snap into focus. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

On off-white, build a short vertical picker left of a stationary black “in Frame”. Set Photos with a multicolour iris at top, Video with a purple play symbol in the middle, Audio with a coral icon below. Active text is blue on a lifted white pill. Inactive rows are translucent and softly defocused. Make each row a reusable icon-and-type unit and the selection lens an independent rounded mask.

Treat the interface like a real product. Model the bevels and recesses that catch light, space icon and type planes independently and clip content to each control. Use a long product lens, continuous corner radii and broad softbox reflections where material warrants them. Keep interface text sharp through the move. Preserve the clean negative space.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–23  Open close to the multicoloured iris in the lens. Move back and slightly right to reveal the stationary ending. Feed the word Photos behind the lens from the left while the other choices are glimpsed just outside focus.
• Frames 9–43  Flick the strip up by two row heights. Resolve Video briefly on its way past, then brake on Audio for six frames. Derive blur, scale and opacity continuously from distance to the fixed focal band. Keep the lens itself crisp.
• Frames 35–59  Reverse just one row with a quick, decisive magnetic catch. Stop Video 4 px below its mark and recover once. Delay the purple play glyph two frames behind the text, allowing it a small turn within its disc.
• Frames 48–69  Let a short highlight travel across the pill lip and restore the exact white background. Adjust the camera’s lateral position until “Video in Frame” reads as one continuous line.
• Frames 70–90  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Keep one instance of each label and a stable baseline under the lens. Avoid blurred letter edges in the active row. Optional soft wheel detents at 26, 37 and 53. Compare the hold to the reference side by side. Inspect frames 13, 40, 51 and 69 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 90 frames, the 3-second duration and the still ending.

---

## 8. Modes Carousel (4s)
**Concept:** A quick swipe carries the cards past centre. The teal Modes card snaps back as the glass controls catch up.

Build the attached carousel in Blender with separate rounded cards, clipped wallpapers, glass controls and editable labels. One silent shot, 4s, 16:9, 30 fps.

Start close on the coral card. Swipe the strip right while the camera glides slightly left and back. Let each wallpaper lag inside its mask. Drive the active dot from the strip position so it glides exactly one stop left. Coast just past the teal card, then spring back once. The linked Modes pill follows three frames later. Keep the controls anchored below. As the card seats, carry a teal reflection across Personalize to the plus button, which dips and rebounds. Hold the reference crop for the final half-second, including both partial cards.

No AI video. Deliver a packed .blend and 720p preview before 4K.

---

## 9. Gear Search (4s)
**Concept:** A field of floating camera gear slips past the lens. Focus brackets find each tool and leave a clear space for Gear Search.

Create “Gear Search” as a finished 4-second, 16:9 animation in one continuous shot. A field of floating camera gear slips past the lens. Focus brackets find each tool and leave a clear space for Gear Search. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Frame a pale grey board with a staircase title “Gear” above “Search”, black on offset white rectangles, and a blue square with a magnifier. Surround the centre with distinct bracketed cutouts of a camera upper left, lens upper middle, headphones upper right, light high right, tripod right, gimbal lower right, monitor below and shotgun mic lower left. Allow edge cropping as shown. Keep the centre empty until the search resolves.

Treat the interface like a real product. Model the bevels and recesses that catch light, space icon and type planes independently and clip content to each control. Use a long product lens, continuous corner radii and broad softbox reflections where material warrants them. Keep interface text sharp through the move. Preserve the clean negative space.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–39  Approach through the front lens element. Dolly back briskly as a curved reflection passes through the glass. Let the nearer monitor and light enter from opposite frame edges faster than the camera body and headphones behind them.
• Frames 13–62  Follow a shallow clockwise sweep of focus toward the centre. Contract the four crop corners around each tool as the focal plane passes it. Give the tripod a small settling tilt, the gimbal an opposing stabilised swing and the headphones a short hinge rotation.
• Frames 39–85  Pull the central camera and lens cards clear of the negative space. Uncover “Gear” from right to left and “Search” from left to right on interlocking tracks. The blue magnifier arrives at the endpoint with slight spring travel.
• Frames 65–99  The magnifier lens catches and briefly enlarges the last letter as it passes. Settle it inside the blue square. Flatten the focal plane across the spread and hold the scattered edge cuts.
• Frames 100–120  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Check that no bracket crosses the type, gear does not duplicate and the magnifier stops clear of the final h. Optional autofocus lock at 80. Compare the hold to the reference side by side. Inspect frames 17, 44, 68 and 99 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 120 frames, the 4-second duration and the still ending.

---

## 10. Start a Project (3s)
**Concept:** A pointer catches the chevron, opens a project menu and closes it with a soft mechanical click.

Create “Start a Project” as a finished 3-second, 16:9 animation in one continuous shot. A pointer catches the chevron, opens a project menu and closes it with a soft mechanical click. Deliver working local animation and editable project files.

Set up
Check for local Blender or a connected local Blender MCP. Work in a fresh scene, preserve my open files and use new filenames. If neither is available, create an equivalent local WebGL or native scene with independent layers, real depth where needed and deterministic frame stepping. If you cannot run it here, give me runnable source and brief launch instructions. Avoid AI video, paid services and cloud rendering.

Build the held frame first
If I supply an image, inspect it before building. Match its layout, materials, type and palette. An edited reference overrides the defaults below. Adapt the moving parts to my edits while keeping the timing. Without an attachment, use this art direction and ask for a missing hero asset only if essential.

Rebuild one midnight-navy split capsule exactly halfway down a pure white field. Width 50% of frame, height 14%. Inside, set “Start a project” in white with generous padding, a fine vertical separator at 80% and a small downward chevron. Use a black pointer with white rim, tip hotspot and faint contact shadow just under the chevron. Make one temporary two-row menu reading “Blank project” and “From template”.

Treat the interface like a real product. Model the bevels and recesses that catch light, space icon and type planes independently and clip content to each control. Use a long product lens, continuous corner radii and broad softbox reflections where material warrants them. Keep interface text sharp through the move. Preserve the clean negative space.

Animate at 30 fps
These are overlapping absolute frame ranges. Start in motion. Use weighted acceleration and ease through the camera targets without stopping between them. Spring only the specified details. Keep straight edges and text stable. Frame the action in depth instead of zooming a flattened screenshot.

• Frames 1–25  Open on the right cap at 1.3×. Pull the body leftwards from the circular end as the pointer arcs in from below right. Unmask the title against the moving left cap. Let the separator grow from the centre as the camera travels to the button midpoint.
• Frames 14–39  The tip crosses the cap at speed, corrects slightly, then presses on frame 25. Depress only that segment about 2 px. Invert the chevron as a white panel hinges down behind it. Reveal both rows under one moving mask.
• Frames 31–55  Carry the cursor down to From template. An understated selection wash trails the tip into the second row. Curve back toward the chevron, letting the selection clear as it leaves. Keep the button title steady.
• Frames 48–69  A second click closes the panel, releasing the divider and returning the chevron to its down position. End on the source hover pose, with a crisp shadow beneath the lifted cursor.
• Frames 70–90  Hold the exact reference composition, including the camera and all visible elements, for a clean edit point.

Quality check
Test the click hotspot at frames 25 and 53. No panel remnants, duplicate cursors or accidental project creation. Optional quiet down/up pair at each press. Compare the hold to the reference side by side. Inspect frames 18, 36, 51 and 69 for clipping, drift, unreadable type or unstable shadows. Check the entire shot at real speed. Fix problems before delivery.

Show me the final still and a lightweight 1280 × 720 motion preview first. Wait for approval before the full render unless I already asked for final output. Then export a clean silent 3840 × 2160 H.264 MP4 at 30 fps plus the editable scene with assets packed or linked by relative paths. Keep any requested audio separate in a 48 kHz stereo WAV. Omit music and voice. Reopen the files and verify all 90 frames, the 3-second duration and the still ending.

---
