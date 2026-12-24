# Style Playbook: Widgets & Pop-Ups

**When to use:** Modern floating cards, streaming/app pop-ups, trackers, rounded-corner glass widgets
**Total Motion Blueprints:** 10

> **Adaptation Rule:** NEVER copy the example topic/text literally. Study the camera movement, lighting, layering, 30fps timing beats, and easing curves below, then build a 100% custom animation tailored to the **current video's exact spoken dialogue, names, locations, dates, and `REFERENCE_BIBLE.md` palette** using local Three.js / Headless Chrome CDP 3D / GiveMotion / Blender 5.3 (Eevee) at the user's chosen aspect ratio.

---

## 1. ZANEFLIX (7.5s)
**Concept:** A streaming intro opens into a scrolling carousel. The cursor settles on Apple Style and the preview fills the screen.

10  /  WIDGETS & POP-UPS
ZANEFLIX   •   From the loading screen to the movie

Render a 7.5-second UHD animation for a creator's intro. The fictional streaming service is called ZANEFLIX. The joke is the name. Treat everything else like the launch film for a premium product. Use a single flowing shot with a purpose behind every camera movement. Design for 16:9 at 3840 × 2160 with 450 interface frames at 60 fps and a stereo 48 kHz mix. Work locally. No AI video, cloud rendering or paid generation.

If the ZANEFLIX source kit is attached, unpack a working copy, read README.txt and use its renderer, footage, assets and timing as the starting point. On macOS run its local build when supported. If you need another implementation, use native drawing or a WebGL renderer with a deterministic frame clock. Keep artwork, type, pointer and projected panels separate. Use the supplied footage. For a custom version, substitute three landscape clips and two supporting stills. Ask for any missing clips instead of inventing replacements.

OPENING   /   0.00–1.53 seconds
In near-black navy, reveal the eight letters of ZANEFLIX across the center. Use extra-bold, tightly tracked sans-serif capitals. Stagger the characters left to right by about three frames. Start nearly edge-on with alternating vertical offsets. Unfold them to a common baseline as the wide tracking contracts. Let the letters settle once, with the last X catching a slim moving reflection. Finish ZANE in pearl white and FLIX in glacial blue fading into cobalt. The word fills just over half the width. A thin light races along a loading bar beneath it. Let the word hold long enough to read, then bring the camera through a soft focus change into the home screen.

HOME   /   1.23–2.10 seconds
Use the same wordmark in the upper left. Center a dark glass capsule with Home, Movies, Series and My List. Set a thin search icon and a small Z avatar at the right. Use the same title-free shot of the centre-parted, square-glasses character in a navy hoodie holding a luminous cube for both the hero and the Animation card. Place the film on the right of the hero, with a dark falloff beneath the typography. On the left, set ZANEFLIX ORIGINAL, then PARADOX, a compact metadata line and a white Play now control with a circular plus beside it.

Below Explore Collections, raise five 16:9 tiles above the lower edge. Rotate each from an oblique starting angle with four frames between starts. Play the hero footage inside Animation. Use the book and key for Fantasy, the purple phone for Apple Style, the boat for Travel and the bank for History. Bring the pointer in before the last tile settles.

CAMERA AND SCROLL   /   1.90–4.70 seconds
At frame 114, begin a smooth 70-frame camera push toward Animation. Follow the pointer along a shallow arc. Let the hero and navigation recede into soft focus while the selected tile grows from one sixth to over half the screen width. Shift the heading toward the top center. Show a small animated equalizer, a round Play control and the secondary title Paradox.

Start the first wheel move near frame 181. Slide the row left over roughly 42 frames and settle on Fantasy / Oracle. Carry the lighting from cobalt to amber as the key rises. Let the eye register the image before starting the next move. The second wheel gesture starts at frame 252 and takes 26 frames. Keep its quicker snap. Land on Apple Style / Focus Mode. The ambient light becomes violet. Give both moves a 5% overshoot and one gentle recovery. The cursor takes short natural arcs while the tiles travel under it.

GLASS DETAIL   /   4.70–5.50 seconds
Track toward the right end of the Apple Style card. It grows to about three quarters of the frame width. Move the heading and indicators out of the way. Keep the featured card in focus and angle its neighbors away. Project the artwork, text and controls together on each separate surface. Preserve a visible gap between the rounded silhouettes. Use a radius near 6.5% of tile width, a narrow tinted bevel, an inset reflection and a fine bright lip. Sweep one specular highlight around the lower-right corner. On hover, expand the translucent Play circle into white with a dark triangle. At frame 330 the cursor compresses the control and the panel responds with a small dip.

PAYOFF   /   5.50–7.50 seconds
Continue the very same phone clip through the click. Ease the card into a full-screen rectangle by frame 374. Gradually remove corner rounding, perspective, cursor, rim and card text. Preserve image continuity. The purple phone lifts as waves spread behind it and the clock blooms into a glass widget. Let “Time to Work” resolve, followed by “On” and the confirmation check. Add a minimal player strip with a moving progress line, pause icon, Focus Mode and remaining time. End on the completed widget.

FINISH
Use a short shutter, with denser temporal sampling during wheel moves. Preserve 30 fps source footage inside the 60 fps interface. Keep lettering crisp in holds. Score the wordmark with a rising glass chord, pan the entrance taps across the row, give the first swipe a longer breath, and sync a soft click and the phone's own confirmation chime. Leave headroom for narration.

Render the 4K movie, then check frame count, duration, audio and the cursor contact. Inspect glass edges in motion, make sure the first zoom is more gradual than the second swipe and confirm the film that opens is the purple phone. Deliver the finished movie and editable files.

---

## 2. Travel Fund (4s)
**Concept:** Two contactless cards slide out of a wallet as the balance rolls into place.

Animate this attachment in a fresh Blender scene. 4s, 16:9, 30 fps. Keep the widget on separate editable layers, with a clean background plate.

Build a matte wallet and two rounded inserts in a real recessed pocket. Start tight on the mint card’s contactless symbol as a highlight runs across the arcs. Lift the wallet and ease the lens back. Slide the teal 1280 card up behind the mint 6432 card, dragging the front card a little before gravity settles it lower. Roll only the changing balance digits in clipped columns, landing on $8,420.50 as the cards stop. Light the Active dot once. Keep the decimal anchored and let the floating shadow widen beneath the wallet.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 3. Plays This Week (5s)
**Concept:** Seven beats draw the weekly play count across a violet glass chart.

Animate this attachment in a fresh Blender scene. 5s, 16:9, 30 fps. Keep the widget on separate editable layers, with a clean background plate.

Build a translucent purple tile, a seven-point spline and a play counter with tabular figures. Begin on the leftmost dot. Follow a luminous bead across the chart, slowing slightly over each crest and accelerating downhill. Pin each visited dot and let its vertical rule trail toward the correct day. Roll the total with the bead’s progress. At the final Sunday peak, land exactly on 84,216 and let the tiny top waveform echo the last two rises. Ease back to the full tile with +12.4% clearly legible. Preserve the actual peaks and dips.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 4. Astra Model Picker (4s)
**Concept:** A cursor picks GPT 6.3 ASTRA. A checkmark lands and a violet-to-blue pulse traces the edges of the prompt box.

Create “Astra Model Picker” locally in a fresh Blender scene. One continuous shot, 4s, 16:9, 30 fps. The attached still is the selection moment at frame 78. Match its exact words, icons, ink-black glass, fine border and violet-to-blue lighting. Respect any edits in my reference.

Build the composer, pills, dropdown, row highlight, checkmark and cursor as separate bevelled layers. Use editable type. Keep the faint character grid behind the interface and the camera almost square to it.

Frames 1–32. Open on the closed composer with “Zane Hoyer library” already typed. Drift closer as the cursor sweeps up from below, eases onto Model and presses. Compress the pill briefly, pivot the chevron and unfold the menu from its top edge with a small damped settle.

Frames 33–73. Guide the pointer through Claude Opus 5.5 and Fable 5.2 to GPT 6.3 ASTRA. A single soft highlight follows the pointer between rows, trailing by two frames. Let it pick up the violet-blue gradient as the pointer slows.

Frames 74–93. Click once. Draw the white tick, brighten the rim and send two thin rounded echoes out from the composer. Match the still on 78. Fold the menu away as the chosen label slides into the widening Model pill. Keep adjacent controls anchored. Let the cursor arc offscreen.

Frames 94–120. Fade the echoes, ease back and hold the selected state for the final 12 frames. Check the label spacing, pointer contact and sharp type. Deliver a silent 720p preview and packed .blend before 4K. If Blender is unavailable, return runnable local source. No AI video.

---

## 5. Autumn (4s)
**Concept:** An illuminated temperature dial turns and the cold light rises beneath 12°.

Animate this attachment in a fresh Blender scene. 4s, 16:9, 30 fps. Keep the widget on separate editable layers, with a clean background plate.

Model a smoked-glass rounded square, a recessed arc of fine ticks and a thin pivoting needle. Open close on a run of passing ticks. Draw back as the needle sweeps clockwise, slowing past its target and returning a fraction. Roll the digits in separate masked columns from 8 to 12, carrying the tens place at 10. Sync a cool band of light rising through the silver numerals to the needle’s deceleration. Settle on Autumn and 12° with the degree mark pinned and the bottom rim bright but detailed.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 6. Field Kit (5s)
**Concept:** Four kit tiles unfold around a common seam, each piece of gear settling in its own way.

Animate this attachment in a fresh Blender scene. 5s, 16:9, 30 fps. Keep the widget on separate editable layers, with a clean background plate.

Make four independent rounded panels with clipped ivory product layers, separate type and arrow buttons. Start close to the cross where the tiles meet. Unfold the left and right pairs from that seam with a short diagonal delay as the camera rises overhead. Give each piece one restrained follow-through during the unfold. Turn the camera reels, flex the mic boom, sweep a reflection over the light grid and settle the tripod head. Slide the two-line names out from under their panel masks together. Keep equal gutters and the intentional product crops.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 7. Weekend Routes (4s)
**Concept:** A stack of route photos fans open to reveal three ways home.

Animate this attachment in a fresh Blender scene. 4s, 16:9, 30 fps. Keep the widget on separate editable layers, with a clean background plate.

Make three thick white photo mounts with rounded corners and individual printed landscapes. Begin overhead on a single aligned stack. Push the desert print upward as the valley and coast swing apart about different lower corners. Let the coast pass closer to lens and cast a moving shadow on the desert print. Tip the camera gently back to level as the side prints settle at opposing angles. Use the space they uncover to reveal “The scenic way home.” and draw the Explore routes outline once around its label. Match the pictured overlap order exactly.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 8. Edit Modes (4s)
**Concept:** A glass selector slides across the toolbar and the scissors close on Trim.

Animate this attachment in a fresh Blender scene. 4s, 16:9, 30 fps. Keep the widget on separate editable layers, with a clean background plate.

Model a black pill rail and a thick lavender lens with rounded bevels. Begin from a low angle over the film icon. Slide the lens toward audio with a brisk flick, then let it spring back into the middle detent. Track its first move and ease to a fixed overhead view before it returns. The passing lens magnifies each stationary icon slightly. On centre contact, rotate the two scissor halves about their shared screw for a single snip and uncover Trim below. Keep the white glyphs readable through the glass and the grid absolutely still.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 9. Night Mode (4s)
**Concept:** A glass switch glides through Auto and cools the whole interface as it lands on Night.

Animate this attachment in a fresh Blender scene. 4s, 16:9, 30 fps. Keep the widget on separate editable layers, with a clean background plate.

Build a frosted three-stop track over a soft grey surface. Begin with the clear thumb resting on Day. Wind it back a few pixels before sliding to Auto. Let the horizon icon catch a quick band of warm light, then accelerate into Night without stopping. Carry the camera slightly right with the thumb and ease wide as the lavender core lights up from the crescent. Compress the rim a touch on arrival and let the shadow settle. Lock all labels in place. Finish with Day and Auto dimmed and the moon perfectly crisp.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---

## 10. Next Turn (5s)
**Concept:** The road bends under a fixed marker as the next left comes into view.

Animate this attachment in a fresh Blender scene. 5s, 16:9, 30 fps. Keep the widget on separate editable layers, with a clean background plate.

Build a shallow road in perspective inside a rounded matte. Start close behind the white navigation marker, keeping it anchored while the road slides underneath. Follow the cyan spline through a gentle bend, banking only the road camera a degree or two. Count down from 400 m in ten-metre steps. As the distance reaches 350 m, ease outward to reveal the full black tile and draw the left arrow from stem to tip above Harbour Rd. Keep the red 50 badge and typography level on a separate overlay. Stop before the turn.

Overlap actions with smooth easing. Hold the reference composition for 12 frames. Deliver a packed .blend and 720p preview before 4K. Without Blender, return runnable bpy. No AI video.

---
