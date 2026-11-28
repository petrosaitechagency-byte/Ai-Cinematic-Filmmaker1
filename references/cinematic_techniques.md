# Cinematic Techniques Library — 424 Techniques

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

The full working vocabulary of the crew's Director of Photography and Editor. Each technique has a plain-English definition and a **prompt phrase** that AI image and video models understand.

Category structure and technique names follow the public [Méliès Cinematic Techniques](https://melies.co/cinematic-techniques) library. All definitions and prompt phrases here are written independently. Viral looks marked † were interpreted from their names; check the Méliès page for the exact preset.

## How to use

- Per shot, in `beats.json`: `"techniques": ["dolly-in", "rembrandt-lighting", "85mm-portrait"]`
- Per beat (every shot): `"look": ["warm-amber", "atmospheric-haze"]`
- `scripts/compile_prompts.py` turns them into prompt text; editing techniques become edit notes.
- `scripts/validate_project.py` flags unknown techniques, more than one camera movement per shot, and time effects (slow motion, reverse, time-lapse…) on shots with lip-synced dialogue.
- Browse: `python scripts/list_techniques.py --category lighting` · `--search rain` · `--industry nollywood`

## AI Rules of Thumb

1. **One camera movement per shot.** Stacked moves melt faces.
2. **Never put slow motion, speed ramps, reverse or time-lapse on a dialogue shot.** Lip-sync breaks. Put speech on a real-time shot next to it.
3. **Name the cause of a look.** "Rain backlit by a street lamp" works; "cinematic vibe" doesn't.
4. **Movement plus lens plus light** is the minimum for a cinematic shot.
5. **Editing techniques happen in the edit,** not inside one generation, unless the tool supports multi-shot (Kling, Seedance, Wan).

## Industry Starting Points

**Nollywood**

- *confrontations:* `master-shot`, `over-the-shoulder-coverage`, `push-in`, `reaction-shot`, `low-angle`, `rembrandt-lighting`
- *revelations:* `slow-zoom-in`, `rack-focus`, `epiphany`, `crash-zoom-in`, `dolly-zoom`
- *status and power:* `low-angle`, `central-framing`, `symmetry`, `hero-cam`, `high-angle`
- *Lagos glamour:* `aerial-pullback`, `golden-hour`, `anamorphic`, `warm-amber`, `practical-lighting`, `glam`
- *village and epic:* `establishing-shot`, `dust-and-sand`, `smoke`, `candlelight`, `volumetric-light`, `crane-down`
- *spiritual and horror:* `underlighting`, `low-key-lighting`, `fog`, `dutch-angle`, `double-exposure`, `low-shutter`

**Hollywood**

- *suspense:* `dolly-in`, `static-locked-off`, `low-key-lighting`, `negative-space`, `telephoto-compression`, `cross-cutting`
- *action:* `tracking-shot`, `handheld`, `whip-pan`, `speed-ramp`, `match-on-action`, `quick-cuts`
- *drama:* `medium-close-up`, `three-quarter-angle`, `soft-light`, `motivated-lighting`, `shallow-focus`, `natural-grade`
- *spectacle:* `crane-up`, `aerial`, `blockbuster-gloss`, `teal-and-orange`, `anamorphic-flare`, `volumetric-light`
- *thriller night:* `neo-noir`, `wet-down`, `neon-practicals`, `rain`, `low-angle`, `steadicam`

**Bollywood**

- *hero and heroine entry:* `hero-cam`, `slow-motion`, `low-angle`, `backlight`, `dust-and-sand`, `speed-ramp`
- *songs:* `choreo`, `crane-up`, `360-degree-orbit`, `whip-pan`, `hyper-saturation`, `dissolve`, `montage`
- *romance:* `85mm-portrait`, `golden-hour`, `bokeh`, `glam`, `arc-left`, `slow-motion`
- *family emotion:* `reaction-shot`, `push-in`, `soft-light`, `warm-amber`, `two-shot`
- *festivals and weddings:* `hyper-saturation`, `practical-lighting`, `group-shot`, `aerial`, `steadicam`, `particles`

**Advert**

- *hooks (0-2 s):* `crash-zoom-in`, `eating-zoom`, `whip-pan`, `smash-cut`, `light-flash`, `through-object-in`
- *product hero:* `product`, `slider-shot`, `lazy-susan`, `macro`, `rim-light`, `clean-frame`, `bolt-cam`
- *UGC and social:* `handheld`, `first-person`, `selfie-twin`, `jump-cut`, `naturalistic-ambient`, `fourth-wall`
- *food:* `eating-zoom`, `steam`, `macro`, `speed-ramp`, `overhead-top-down`, `warm-amber`
- *luxury:* `glam`, `anamorphic`, `low-key-lighting`, `slow-motion`, `symmetry`, `rim-light`

## Camera Movement (86)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Slow Zoom In** | `slow-zoom-in` | Gradual optical zoom toward the subject; the camera stays put, so perspective doesn't change. | slow steady optical zoom in from a fixed camera position, no camera travel |
| **Slow Zoom Out** | `slow-zoom-out` | Gradual optical zoom away, revealing context around the subject. | slow optical zoom out from a fixed position, gradually revealing the surroundings |
| **Crash Zoom In** | `crash-zoom-in` | Violent, near-instant zoom onto a detail or face for shock or comedy. ⚠️ no dialogue | sudden crash zoom in, snapping from wide to a tight close-up in a fraction of a second |
| **Crash Zoom Out** | `crash-zoom-out` | Near-instant zoom out that exposes a surprising situation. ⚠️ no dialogue | sudden crash zoom out, snapping from a close-up to a wide reveal |
| **Dolly In** | `dolly-in` | Camera physically travels toward the subject on track; foreground and background shift with parallax. | camera physically dollies forward on a track toward the subject, fixed lens, visible foreground parallax, no zoom |
| **Dolly Out** | `dolly-out` | Camera physically travels backward away from the subject, isolating it in growing space. | camera dollies smoothly backward on a track away from the subject, fixed lens, parallax, the space around them growing |
| **Dolly Left** | `dolly-left` | Camera slides sideways to the left on track, parallel to the action. | smooth lateral dolly to the left, parallel to the subject, steady height |
| **Dolly Right** | `dolly-right` | Camera slides sideways to the right on track, parallel to the action. | smooth lateral dolly to the right, parallel to the subject, steady height |
| **Pan Left** | `pan-left` | Camera swivels horizontally to the left on a fixed head. | camera pans left on a fixed tripod head, smooth and steady |
| **Pan Right** | `pan-right` | Camera swivels horizontally to the right on a fixed head. | camera pans right on a fixed tripod head, smooth and steady |
| **Tilt Up** | `tilt-up` | Camera pivots upward on a fixed head, revealing height or power. | camera tilts up from a fixed position, revealing height |
| **Tilt Down** | `tilt-down` | Camera pivots downward on a fixed head, revealing what lies below. | camera tilts down from a fixed position, revealing the ground or a detail below |
| **Whip Pan** | `whip-pan` | Very fast pan that blurs the frame between two points; energetic link or transition. ⚠️ no dialogue | fast whip pan with heavy motion blur snapping to the next subject |
| **Whip Tilt** | `whip-tilt` | Very fast vertical tilt with motion blur, linking top and bottom of a scene. ⚠️ no dialogue | fast whip tilt with motion blur snapping up or down to the next subject |
| **Pedestal Up** | `pedestal-up` | The whole camera rises vertically without tilting, like an elevator. | camera rises straight up on a pedestal, keeping a level horizon, no tilt |
| **Pedestal Down** | `pedestal-down` | The whole camera lowers vertically without tilting. | camera lowers straight down on a pedestal, level horizon, no tilt |
| **Crane Up** | `crane-up` | Camera rises on a crane arm, often revealing scale or ending a scene. | sweeping crane up, the camera rising high above the subject to reveal the wider scene |
| **Crane Down** | `crane-down` | Camera descends on a crane from height into the action. | sweeping crane down from high above, descending into the action at eye level |
| **Crane Over** | `crane-over` | Camera arcs up and over an obstacle or crowd to reveal what's beyond. | crane move rising up and over the foreground obstacle to reveal the scene beyond |
| **Jib Shot** | `jib-shot` | Short crane-arm move combining rise or fall with a gentle arc. | smooth jib arm move, gently rising and arcing around the subject |
| **360-Degree Orbit** | `360-degree-orbit` | Camera circles completely around the subject. | full 360-degree orbit around the subject at constant distance and height |
| **Arc Left** | `arc-left` | Camera travels on a curved path to the left around the subject. | camera arcs left around the subject on a curved path, keeping them centered |
| **Arc Right** | `arc-right` | Camera travels on a curved path to the right around the subject. | camera arcs right around the subject on a curved path, keeping them centered |
| **Tracking Shot** | `tracking-shot` | Camera moves alongside a moving subject, keeping pace. | tracking shot moving alongside the subject at walking pace, keeping them in frame |
| **Follow Shot** | `follow-shot` | Camera follows behind the subject as they move through space. | camera follows close behind the subject as they move forward |
| **Steadicam** | `steadicam` | Smooth floating handheld movement through complex spaces. | smooth floating Steadicam move gliding through the space with the subject |
| **Handheld** | `handheld` | Operator-held camera with natural shake; immediacy and tension. | handheld camera with natural organic shake, documentary immediacy |
| **Gimbal Shot** | `gimbal-shot` | Stabilized handheld movement, smoother than handheld, more agile than dolly. | stabilized gimbal move, smooth and agile, following the action closely |
| **FPV Drone** | `fpv-drone` | First-person drone diving and weaving at speed through spaces. ⚠️ no dialogue | FPV drone shot diving and weaving at high speed through the environment |
| **Aerial Pullback** | `aerial-pullback` | Drone pulls back and up from a subject to reveal the landscape. | aerial drone pulling back and rising away from the subject to reveal the vast landscape |
| **Aerial Push In** | `aerial-push-in` | Drone pushes forward from height toward a location or subject. | aerial drone pushing forward and descending toward the subject |
| **Push In** | `push-in` | Slow forward move to intensify attention or emotion. | slow deliberate push in toward the subject's face, tension building |
| **Pull Out** | `pull-out` | Slow backward move that reveals context or isolation. | slow pull out away from the subject, revealing their isolation in the space |
| **Static Locked-Off** | `static-locked-off` | Camera does not move at all; composition does the work. | static locked-off camera on a tripod, no camera movement at all |
| **Dolly Zoom** | `dolly-zoom` | Dolly and zoom in opposite directions: the subject stays the same size while the background warps (vertigo effect). | dolly zoom vertigo effect: camera moves while zooming the opposite way, subject stays the same size while the background stretches |
| **Dutch Roll** | `dutch-roll` | Camera rotates around the lens axis during the shot, tipping the horizon. | camera slowly rolls around the lens axis, the horizon tipping into a Dutch tilt |
| **Camera Roll** | `camera-roll` | Full or partial rotation of the frame around the lens axis. | the frame rotates around the lens axis, a disorienting camera roll |
| **Double Dolly** | `double-dolly` | Subject and camera both move on parallel paths; the subject seems to float. | double dolly: the subject glides forward as if floating while the camera tracks backward in sync |
| **SnorriCam** | `snorricam` | Camera rigged to the actor's body, facing them; the world moves while they stay fixed. | body-mounted SnorriCam rig facing the character, their face locked in frame while the world lurches behind them |
| **Locked-On** | `locked-on` | Camera stays rigidly fixed to a moving subject so the subject never moves in frame. | camera locked onto the moving subject so they stay perfectly fixed in frame while the background moves |
| **Walk and Talk** | `walk-and-talk` | Characters walk and converse while the camera leads or tracks them. | walk-and-talk: camera leads the characters backward as they walk side by side talking |
| **Hyperlapse** | `hyperlapse` | Moving time-lapse: the camera travels a long path in sped-up time. ⚠️ no dialogue | hyperlapse: camera travels through the city in sped-up time, smooth stabilized movement |
| **Slider Shot** | `slider-shot` | Short, smooth lateral move on a slider; subtle parallax for products and details. | short smooth slider move sideways, subtle parallax across the detail |
| **Lazy Susan** | `lazy-susan` | Subject rotates on a turntable while the camera stays still. | the subject rotates slowly on a turntable while the camera stays fixed |
| **Bolt Cam** | `bolt-cam` | High-speed robotic arm whips the camera through a precise fast path, often with slow motion. ⚠️ no dialogue | high-speed robotic arm whips the camera through a fast precise arc around the subject, ultra-crisp slow motion |
| **Aerial** | `aerial` | Any shot from a drone, helicopter or great height. | high aerial view from a drone, sweeping over the landscape |
| **Arc** | `arc` | Camera moves on a curved path around the subject. | camera arcs around the subject on a smooth curved path |
| **Choreo** | `choreo` | Camera moves in sync with performers like a dance partner, ending on a shared stop. | camera choreographed with the performers, moving in rhythm with their steps and turns like a dance partner |
| **Conveyor** | `conveyor` | Subjects pass in front of a stationary camera as if on a conveyor belt. | subjects glide past the fixed camera one after another as if on a conveyor belt |
| **Dolly** | `dolly` | Camera travels on wheels or track for smooth movement. | smooth dolly move on a track |
| **Falling** | `falling` | Camera falls or drops with or toward the subject. ⚠️ no dialogue | the camera falls freely downward, the world rushing past |
| **Fixed Cam** | `fixed-cam` | Camera fixed to an object or vehicle, moving with it. | camera rigidly mounted to the moving object, moving with it |
| **Omnidirectional** | `omnidirectional` | Camera moves freely in all directions through space, defying normal rigs. | camera moves freely in every direction, floating through space without constraints |
| **Pan** | `pan` | Horizontal swivel of the camera on a fixed point. | smooth horizontal pan across the scene |
| **Parallax** | `parallax` | Movement that separates foreground, midground and background layers. | lateral camera move creating strong parallax between foreground, midground and background layers |
| **Pass Through** | `pass-through` | Camera passes through a gap, window, crowd or object into a new space. | camera passes smoothly through the gap into the next space |
| **Tilt** | `tilt` | Vertical pivot of the camera on a fixed point. | smooth vertical tilt of the camera |
| **Trucking** | `trucking` | Camera moves sideways alongside the subject (truck left/right). | camera trucks sideways alongside the subject |
| **Wandering** | `wandering` | Drifting, searching camera movement with no fixed target; dreamlike or observational. | the camera drifts and wanders slowly through the space as if searching |
| **Zoom** | `zoom` | Change in focal length to enlarge or reduce the subject without moving the camera. | optical zoom from a fixed camera position |
| **Eyes In** | `eyes-in` | Fast push into a character's eye, as if entering their mind. ⚠️ no dialogue | rapid push into the character's eye, the iris filling the frame |
| **Mouth In** | `mouth-in` | Push into a character's open mouth as a transition into another space. ⚠️ no dialogue | the camera pushes into the character's open mouth, transitioning into darkness |
| **Eating Zoom** | `eating-zoom` | Quick zoom snapping in on the moment of a bite, ending with food filling the foreground. | quick zoom snapping in on the moment of the bite, the food filling the foreground, camera fixed in place |
| **Buckle Up** | `buckle-up` | Camera fixed inside a moving vehicle with the passengers; the outside streaks past. | camera fixed inside the moving car cabin beside the passengers, interior sharp, the road streaking past the windows |
| **Car Chasing** | `car-chasing` | Camera vehicle pursues a moving car at speed. | camera car chases the speeding vehicle from behind at high speed, low to the road |
| **Car Grip** | `car-grip` | Camera rigged to the outside of a car (hood, door) looking at driver or road. | camera rigged to the car's hood, looking back through the windshield at the driver as the road blurs |
| **Road Rush** | `road-rush` | Camera skims low and fast over the road surface. | camera rushes low and fast over the road surface, asphalt streaking beneath |
| **Flying Cam Transition** | `flying-cam-transition` | Camera flies continuously from one location or scene into another. | the camera flies continuously from one location into the next in a seamless transition |
| **Through Object In** | `through-object-in` | Camera moves into and through an object (keyhole, glass, screen) into a new space. | camera moves forward through the object and emerges inside a new space |
| **Through Object Out** | `through-object-out` | Camera pulls back out through an object to reveal where we were. | camera pulls backward out through the object, revealing the outside space |
| **Super Dolly In** | `super-dolly-in` | Exaggerated, fast, long dolly in for dramatic emphasis. | fast, long dramatic dolly in rushing toward the subject |
| **Super Dolly Out** | `super-dolly-out` | Exaggerated, fast, long dolly out for a dramatic reveal. | fast, long dramatic dolly out rushing away from the subject to a huge reveal |
| **Dolly Zoom In** | `dolly-zoom-in` | Dolly in while zooming out: background expands around a same-size subject. | dolly zoom in: camera dollies forward while zooming out, background expanding around a same-size subject |
| **Dolly Zoom Out** | `dolly-zoom-out` | Dolly out while zooming in: background compresses toward the subject. | dolly zoom out: camera dollies back while zooming in, the background compressing behind the subject |
| **YoYo Zoom** | `yoyo-zoom` | Rapid in-out-in zoom pulses for rhythm or comedy. ⚠️ no dialogue | rapid yo-yo zoom pulsing in and out on the subject |
| **Rapid Zoom In** | `rapid-zoom-in` | Fast zoom toward the subject, quicker than slow zoom but smoother than a crash zoom. | fast zoom in toward the subject |
| **Rapid Zoom Out** | `rapid-zoom-out` | Fast zoom away revealing surroundings. | fast zoom out revealing the surroundings |
| **Head Tracking** | `head-tracking` | Camera locks onto and follows a character's head movement closely. | camera tracks tightly with the character's head as it turns and moves |
| **Hero Cam** | `hero-cam` | Low, rising, slow-motion move that glorifies a character's entrance. | heroic low-angle camera rising slowly as the character strides in, slight slow motion |
| **Robo Arm** | `robo-arm` | Precise motion-control robotic arm movement, often fast and repeatable. | precise motion-control robotic arm move, perfectly smooth and fast |
| **Wiggle** | `wiggle` | Camera rocks a few centimetres between two positions, giving a still image subtle 3D depth. | the camera rocks a few centimetres between two nearby positions, near objects shifting slightly against a still background |
| **3D Rotation** | `3d-rotation` | The scene or subject appears to rotate in three dimensions around the camera. | the scene rotates in three dimensions around the subject |
| **Crane Over The Head** | `crane-over-the-head` | Camera rises and passes directly over a character's head to reveal what they face. | crane rising directly over the character's head to reveal what they are facing |
| **Earth Zoom** | `earth-zoom` | Continuous zoom from space down to a single location (or the reverse). ⚠️ no dialogue | continuous zoom from outer space down through clouds to the exact location |
| **Jib Down** | `jib-down` | Short jib move descending onto the subject. | jib arm descending smoothly toward the subject |
| **Jib Up** | `jib-up` | Short jib move rising away from the subject. | jib arm rising smoothly away from the subject |

## Framing and Shot Size (25)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Extreme Close-Up** | `extreme-close-up` | Only a detail fills the frame: eyes, lips, a ring. | extreme close-up filling the frame with a single detail |
| **Choker Shot** | `choker-shot` | Tight framing from just below the chin to the top of the forehead. | choker close-up, framed from just under the chin to the forehead |
| **Close-Up** | `close-up` | Face fills the frame; emotion and decisions. | close-up on the face |
| **Medium Close-Up** | `medium-close-up` | Head and chest; the primary dialogue frame. | medium close-up from the chest up |
| **Medium Shot** | `medium-shot` | Waist up; body language plus face. | medium shot from the waist up |
| **Cowboy Shot** | `cowboy-shot` | Mid-thigh up, classic Western framing (gun-belt height). | cowboy shot framed from mid-thigh up |
| **Full Body** | `full-body` | Entire figure head to toe, little environment. | full body shot, head to toe |
| **Long Shot** | `long-shot` | Figure small in frame with substantial environment. | long shot, the figure small within the environment |
| **Extreme Long Shot** | `extreme-long-shot` | Vast landscape; people are tiny or absent. | extreme long shot, a tiny figure in a vast landscape |
| **Establishing Shot** | `establishing-shot` | Opens a scene by showing where and when we are. | establishing shot of the location, showing place and time of day |
| **Master Shot** | `master-shot` | Wide continuous coverage of the whole scene's action. | wide master shot covering the whole scene |
| **Two-Shot** | `two-shot` | Two characters share the frame. | two-shot with both characters in frame |
| **Three-Shot** | `three-shot` | Three characters share the frame. | three-shot with all three characters in frame |
| **Group Shot** | `group-shot` | Many characters in one composed frame. | composed group shot of the whole group |
| **Insert Shot** | `insert-shot` | Close detail of an object or action inside a scene. | insert shot of the object, no faces in frame |
| **Cutaway** | `cutaway` | Brief shot of something else in the scene, away from the main action. | cutaway to a related detail elsewhere in the scene |
| **Reaction Shot** | `reaction-shot` | Shows a character's response to what happened. | reaction shot of the listener, lips closed, reacting silently |
| **Over-the-Shoulder Coverage** | `over-the-shoulder-coverage` | Frames one character past the shoulder of another. | over-the-shoulder shot past one character toward the other |
| **Single** | `single` | One character alone in frame within a dialogue scene. | clean single of one character |
| **Cut-ins** | `cut-ins` | Tight shots of parts of the action (hands, objects) within the scene. | cut-in to the character's hands performing the action |
| **Gesture** | `gesture` | Framing that isolates a meaningful gesture. | framing isolating a meaningful hand gesture |
| **Interview** | `interview` | Subject framed slightly off-centre looking just off-lens, documentary style. | interview framing, subject slightly off-centre, looking just off-lens at the interviewer |
| **Product** | `product` | Clean, hero framing of a product. | clean hero product shot, the product centered and perfectly lit |
| **Video Portraits** | `video-portraits` | Living portrait: subject holds still, minimal motion, like a moving photograph. | living video portrait, the subject holding still with subtle breathing and blinking |
| **Wide Shot** | `wide-shot` | Subject and surroundings both clearly visible. | wide shot showing the subject and surroundings |

## Camera Angles (19)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Eye Level** | `eye-level` | Neutral camera height at the subject's eyes. | eye-level camera |
| **High Angle** | `high-angle` | Camera looks down on the subject; vulnerability or smallness. | high-angle camera looking down on the subject |
| **Low Angle** | `low-angle` | Camera looks up at the subject; power or menace. | low-angle camera looking up at the subject, making them imposing |
| **Bird's-Eye View** | `birds-eye-view` | Directly or steeply overhead from great height. | bird's-eye view from high above |
| **Worm's-Eye View** | `worms-eye-view` | From the ground looking steeply up. | worm's-eye view from ground level looking steeply up |
| **Overhead Top-Down** | `overhead-top-down` | Camera directly above, looking straight down. | overhead top-down shot looking straight down |
| **Ground Level** | `ground-level` | Camera placed on the ground, level with the floor. | camera at ground level, lens just above the floor |
| **Dutch Angle** | `dutch-angle` | Camera tilted so the horizon is diagonal; unease. | Dutch angle, the horizon tilted diagonally |
| **Point of View** | `point-of-view` | We see exactly what the character sees. | point-of-view shot through the character's eyes |
| **Profile** | `profile` | Subject seen in full side profile. | subject in full side profile |
| **Three-Quarter Angle** | `three-quarter-angle` | Subject turned about 45° from camera; the most natural AI framing. | three-quarter angle, the subject turned about 45 degrees from the camera |
| **Reverse Angle** | `reverse-angle` | Opposite view, usually the other side of a conversation. | reverse angle from the opposite side |
| **Trunk Shot** | `trunk-shot` | From inside a car trunk looking up at characters. | trunk shot from inside the car boot looking up at the characters |
| **Hip Level** | `hip-level` | Camera at hip height; casual, Western, or gunfight tension. | camera at hip level |
| **Shoulder Level** | `shoulder-level` | Camera at shoulder height, slightly below the eyes. | camera at shoulder level |
| **First-Person** | `first-person` | Immersive first-person view with hands or body visible. | first-person view, the character's own hands visible in frame |
| **Fourth Wall** | `fourth-wall` | Character looks directly into the lens and addresses the audience (use only on purpose). | the character deliberately breaks the fourth wall, looking straight into the lens |
| **Object POV** | `object-pov` | Camera sees from an object's position (inside a fridge, a phone, a safe). | point of view from inside the object, looking out at the character |
| **Incline** | `incline` | Frame rotated just a few degrees; a faint slope rather than a full Dutch angle. | frame rotated just a few degrees, horizon subtly tilted |

## Lighting (41)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Three-Point Lighting** | `three-point-lighting` | Key, fill and back light together; the classic balanced setup. | classic three-point lighting with key, fill and backlight |
| **Key Light** | `key-light` | The main, brightest light shaping the subject. | a strong key light from one side shaping the face |
| **Fill Light** | `fill-light` | Softer light that lifts shadows from the key. | soft fill light gently lifting the shadows |
| **Backlight** | `backlight` | Light from behind separating the subject from the background. | backlight outlining the subject from behind |
| **Rim Light** | `rim-light` | Edge light tracing the subject's outline. | bright rim light tracing the edge of the subject |
| **Kicker** | `kicker` | Side-back light skimming one cheek or edge. | a kicker light skimming one side of the face from behind |
| **Hair Light** | `hair-light` | Top-back light that makes hair glow. | hair light from above and behind making the hair glow |
| **Eye Light** | `eye-light` | Small light that puts catchlights in the eyes. | small eye light creating sparkling catchlights |
| **High-Key Lighting** | `high-key-lighting` | Bright, low-contrast, few shadows; comedy, ads, joy. | bright high-key lighting, low contrast, minimal shadows |
| **Low-Key Lighting** | `low-key-lighting` | Dark, high-contrast, deep shadows; drama, noir, horror. | dramatic low-key lighting, deep shadows, high contrast |
| **Chiaroscuro** | `chiaroscuro` | Painterly extreme light-dark contrast. | chiaroscuro lighting, painterly contrast between deep shadow and pools of light |
| **Rembrandt Lighting** | `rembrandt-lighting` | Key at 45° high, leaving a triangle of light on the shadow cheek. | Rembrandt lighting with a small triangle of light on the shadow-side cheek |
| **Butterfly Lighting** | `butterfly-lighting` | Key high and in front, a small butterfly shadow under the nose; glamour. | butterfly lighting from high in front, a soft shadow under the nose |
| **Loop Lighting** | `loop-lighting` | Key slightly to the side, a small loop shadow from the nose; flattering. | loop lighting, key slightly to one side, small nose shadow |
| **Split Lighting** | `split-lighting` | Light hits exactly half the face; duality, mystery. | split lighting, exactly half the face lit and half in shadow |
| **Short Lighting** | `short-lighting` | Key lights the side of the face turned away from camera; slimming, moody. | short lighting on the side of the face turned away from camera |
| **Broad Lighting** | `broad-lighting` | Key lights the side of the face turned toward camera; open, bright. | broad lighting on the side of the face turned toward camera |
| **Silhouette** | `silhouette` | Subject dark against a bright background. | subject in full silhouette against a bright background |
| **Motivated Lighting** | `motivated-lighting` | Light that appears to come from a visible or logical source. | motivated lighting that appears to come from the visible lamp and window |
| **Practical Lighting** | `practical-lighting` | Lamps, candles and screens in frame that light the scene. | practical lamps in frame lighting the scene |
| **Available Light** | `available-light` | Only the light that exists on location. | available natural light only, no added film lights |
| **Naturalistic Ambient** | `naturalistic-ambient` | Soft, believable everyday light with no visible styling. | naturalistic ambient light, soft and believable |
| **Bounce Light** | `bounce-light` | Light reflected off a surface for soft, warm fill. | warm bounced light reflected softly onto the face |
| **Hard Light** | `hard-light` | Small direct source with crisp shadows. | hard direct light casting crisp defined shadows |
| **Soft Light** | `soft-light` | Large diffused source with gentle shadows. | large soft diffused light, gentle shadow falloff |
| **Side Lighting** | `side-lighting` | Light from 90° to the side; texture and drama. | strong side lighting from 90 degrees revealing texture |
| **Top Light** | `top-light` | Light from directly above; harsh, interrogation or noon. | harsh top light from directly overhead, shadowed eye sockets |
| **Underlighting** | `underlighting` | Light from below; horror or campfire stories. | eerie underlighting from below the face |
| **Cross Lighting** | `cross-lighting` | Two lights from opposite sides crossing on the subject. | cross lighting from two opposite sides |
| **Window Light** | `window-light` | Soft directional daylight through a window. | soft directional daylight through a window |
| **Candlelight** | `candlelight` | Warm flickering low light from candles. | warm flickering candlelight, around 1800K |
| **Neon Practicals** | `neon-practicals` | Coloured neon signs as light sources. | coloured neon signs casting magenta and cyan light |
| **Golden Hour** | `golden-hour` | Warm, low sun shortly after sunrise or before sunset. | warm golden-hour sunlight, low sun, long shadows |
| **Blue Hour** | `blue-hour` | Cool twilight after sunset or before sunrise. | cool blue-hour twilight, deep blue sky |
| **Dappled Light** | `dappled-light` | Light broken into patches through leaves or lattice. | dappled light filtering through leaves onto the subject |
| **Gobo Lighting** | `gobo-lighting` | Light shaped by a cut-out pattern (blinds, windows, foliage). | patterned gobo light, venetian-blind stripes across the face |
| **Volumetric Light** | `volumetric-light` | Visible beams of light through haze or dust. | volumetric light beams cutting through haze |
| **Cameo Lighting** | `cameo-lighting` | Subject lit in a pool of light against a dark background. | cameo lighting, the subject in a pool of light against total darkness |
| **Epiphany** | `epiphany` | A dim scene suddenly brightens on a face at the moment of realisation. | the scene starts dim, then a sudden shaft of light lands on the face at the moment of realisation |
| **Spotlight** | `spotlight` | A hard, round pool of light isolating the subject, like a stage spot. | a hard theatrical spotlight isolating the subject |
| **Glam** | `glam` | Large soft key near and slightly above the lens; flattering, bright catchlights. | glamour lighting, large soft key just above the lens, bright catchlights, smooth flattering skin |

## Composition (32)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Rule of Thirds** | `rule-of-thirds` | Key elements placed on the third lines and intersections. | composed on the rule of thirds, subject on the left third |
| **Golden Ratio** | `golden-ratio` | Spiral-based placement for natural visual flow. | golden-ratio composition |
| **Central Framing** | `central-framing` | Subject dead centre for power, confrontation or symmetry. | subject framed dead centre |
| **Centered Composition** | `centered-composition` | Balanced frame with the main element in the middle. | centered composition with balanced space on both sides |
| **Symmetry** | `symmetry` | Mirror-balanced frame; order, control, unease. | perfectly symmetrical composition |
| **Asymmetry** | `asymmetry` | Deliberately unbalanced frame for tension or dynamism. | deliberately asymmetrical composition |
| **Leading Lines** | `leading-lines` | Lines in the scene guide the eye to the subject. | leading lines in the architecture guiding the eye to the subject |
| **Frame within Frame** | `frame-within-frame` | Doorways, windows or arches frame the subject. | the subject framed within a doorway |
| **Negative Space** | `negative-space` | Large empty area around the subject; isolation. | large negative space around a small subject |
| **Foreground Interest** | `foreground-interest` | An element in the near foreground adds depth. | out-of-focus foreground element adding depth |
| **Layered Depth** | `layered-depth` | Distinct foreground, midground and background layers. | layered depth with foreground, midground and background action |
| **Diagonal Composition** | `diagonal-composition` | Strong diagonals for energy and movement. | strong diagonal composition |
| **Triangular Composition** | `triangular-composition` | Three elements forming a stable triangle. | three figures arranged in a triangular composition |
| **Headroom** | `headroom` | Space between the top of the head and the frame edge. | balanced headroom above the subject |
| **Lead Room** | `lead-room` | Space in front of a moving subject in the direction of travel. | generous lead room in the direction the subject is moving |
| **Short Siding** | `short-siding` | Subject looks toward the near edge of frame; confinement, unease. | short-sided framing, the subject looking toward the near edge of frame |
| **Visual Weight** | `visual-weight` | Balancing bright, large or saturated elements across the frame. | visual weight balanced across the frame |
| **Repetition and Pattern** | `repetition-and-pattern` | Repeated shapes or objects create rhythm. | repeating pattern of identical shapes filling the frame |
| **Figure-Ground** | `figure-ground` | Clear separation between subject and background. | strong figure-ground separation |
| **Tonal Contrast** | `tonal-contrast` | Light subject against dark background or vice versa. | light subject against a dark background, strong tonal contrast |
| **One-Point Perspective** | `one-point-perspective` | All lines converge to a single central vanishing point. | one-point perspective, lines converging to the centre |
| **Vanishing Point** | `vanishing-point` | Composition built around where parallel lines meet. | composition built around a distant vanishing point |
| **Dirty Frame** | `dirty-frame` | Something partially blocks the frame edge, like an out-of-focus shoulder. | dirty frame with an out-of-focus shoulder partially blocking the edge |
| **Clean Frame** | `clean-frame` | Unobstructed view of the subject. | clean, unobstructed frame of the subject |
| **Look Space** | `look-space` | Space in front of a character's gaze. | generous look space in the direction of the character's gaze |
| **Architexture** | `architexture` | Building surfaces fill the frame; people are small scale figures. | facades and architectural grids fill the frame, a person only a tiny scale figure |
| **Reflections** | `reflections` | Subject seen in a mirror, water or glass. | the subject seen through a reflection in glass |
| **Screen in Screen** | `screen-in-screen` | A screen within the frame shows another image. | a screen within the frame showing another image |
| **Tableau** | `tableau` | Staged, painting-like arrangement of figures, held still. | staged tableau, figures arranged like a painting, held still |
| **Void** | `void` | Figure alone against an empty backdrop with no readable location. | the figure alone against an empty black void, no readable location |
| **Voyeur** | `voyeur` | We watch from a hidden vantage point through gaps or foreground cover. | voyeuristic framing from a hidden vantage point through a gap |
| **Windows** | `windows` | A grid of separate openings (lit rooms, panes) becomes the image. | a grid of lit windows on a facade, each pane showing a different scene |

## Lenses and Optics (17)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **14mm Ultra-Wide** | `14mm-ultra-wide` | Extreme width with edge distortion; scale and unease. | 14mm ultra-wide lens, exaggerated perspective |
| **24mm Wide** | `24mm-wide` | Wide and immersive; interiors and environments. | 24mm wide lens |
| **35mm Moderate Wide** | `35mm-moderate-wide` | Natural-wide storytelling lens. | 35mm lens, natural wide perspective |
| **50mm Normal** | `50mm-normal` | Close to human vision; honest. | 50mm normal lens |
| **85mm Portrait** | `85mm-portrait` | Flattering compression and shallow focus. | 85mm portrait lens, shallow depth of field |
| **135mm Telephoto** | `135mm-telephoto` | Compressed background, strong isolation. | 135mm telephoto lens, compressed background |
| **200mm Long Telephoto** | `200mm-long-telephoto` | Extreme compression; surveillance or heat-haze shots. | 200mm long telephoto, extreme compression |
| **Anamorphic** | `anamorphic` | Widescreen squeeze with oval bokeh and horizontal flares. | anamorphic lens, oval bokeh, horizontal lens flares |
| **Spherical** | `spherical` | Standard round-glass look, clean and neutral. | clean spherical lens look |
| **Fisheye** | `fisheye` | Extreme curved distortion. | fisheye lens with strong barrel distortion |
| **Tilt-Shift** | `tilt-shift` | Selective plane of focus; miniature effect. | tilt-shift lens, miniature-like selective focus |
| **Macro** | `macro` | Extreme close focus on tiny details. | macro lens revealing tiny textures |
| **Probe Lens** | `probe-lens` | Long thin lens that gets inside tiny spaces. | probe lens gliding low among tiny objects |
| **Split Diopter** | `split-diopter` | Two planes in focus at once, near and far. | split-diopter shot, both the near face and the far figure in sharp focus |
| **Vintage Cine Glass** | `vintage-cine-glass` | Old lenses with softness, glow and character flares. | vintage cine lens with soft glow and gentle flares |
| **Telephoto Compression** | `telephoto-compression` | Long lens squeezes distance between layers. | telephoto compression stacking the background close behind the subject |
| **Magnification** | `magnification` | Image enlarged as if through a loupe or microscope. | magnified view as if through a loupe |

## Color and Film Look (19)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Teal and Orange** | `teal-and-orange` | Warm skin against cool shadows; blockbuster contrast. | teal-and-orange grade, warm skin against cool shadows |
| **Bleach Bypass** | `bleach-bypass` | Low saturation, high contrast, silvery look. | bleach-bypass look, desaturated with high contrast |
| **Monochrome** | `monochrome` | Black and white. | black-and-white monochrome |
| **Sepia** | `sepia` | Brown-toned antique monochrome. | sepia-toned image |
| **Desaturation** | `desaturation` | Muted colours for bleakness or realism. | heavily desaturated colours |
| **Hyper-Saturation** | `hyper-saturation` | Vivid, pushed colours. | hyper-saturated vivid colours |
| **Cool Blue** | `cool-blue` | Overall cold blue grade. | cold blue colour grade |
| **Warm Amber** | `warm-amber` | Overall warm golden grade. | warm amber colour grade |
| **Filmic Faded** | `filmic-faded` | Lifted blacks, soft contrast, film-print feel. | faded filmic look with lifted blacks and soft contrast |
| **Cross Process** | `cross-process` | Shifted, unnatural colour casts like cross-processed film. | cross-processed colours with green-yellow highlights and magenta shadows |
| **Day for Night** | `day-for-night` | Daytime footage graded to read as night. | day-for-night grade, dark blue moonlit look |
| **Tungsten Balance** | `tungsten-balance` | Warm orange cast from tungsten light balanced for daylight. | warm tungsten colour cast |
| **Moonlight Gel** | `moonlight-gel` | Cool blue light imitating moonlight. | cool blue moonlight |
| **Split Toning** | `split-toning` | Different hues in highlights and shadows. | split toning, warm highlights and cool shadows |
| **Natural Grade** | `natural-grade` | Faithful, realistic colour. | natural, true-to-life colour grade |
| **Color Shift** | `color-shift` | Colour palette shifts during the shot to mark change. | the colour palette gradually shifts during the shot |
| **Vintage** | `vintage` | Period colour like old film stock. | vintage film-stock colours |
| **Palette** | `palette` | A deliberate limited colour palette. | limited deliberate colour palette |
| **Overexposed** | `overexposed` | Blown-out highlights; heat, dream or memory. | overexposed, blown-out highlights |

## Time and Motion (21)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Slow Motion** | `slow-motion` | Action slowed down; emphasis and beauty. Avoid during dialogue. ⚠️ no dialogue | slow motion |
| **Fast Motion** | `fast-motion` | Action sped up; comedy or time passing. ⚠️ no dialogue | fast motion, action sped up |
| **Speed Ramp** | `speed-ramp` | Speed changes mid-shot between slow and fast. ⚠️ no dialogue | speed ramp from real time into slow motion |
| **Freeze Frame** | `freeze-frame` | The image stops on a single frame. ⚠️ no dialogue | the action freezes into a still frame |
| **Time-Lapse** | `time-lapse` | Long period compressed into seconds from a fixed camera. ⚠️ no dialogue | time-lapse, hours compressed into seconds |
| **Step Printing** | `step-printing` | Stuttering, smeared motion from repeated frames. ⚠️ no dialogue | step-printed stuttering motion with smeared trails |
| **Reverse Motion** | `reverse-motion` | Action played backward. ⚠️ no dialogue | the action plays in reverse |
| **Bullet Time** | `bullet-time` | Time nearly stops while the camera moves around the action. ⚠️ no dialogue | bullet time: action frozen in mid-air while the camera sweeps around it |
| **Long Take** | `long-take` | Extended shot without a cut. | one long continuous take |
| **Oner** | `oner` | An entire scene in a single choreographed shot. | the entire scene in a single unbroken oner |
| **Motion Blur** | `motion-blur` | Streaking blur from movement. | strong motion blur on moving elements |
| **Stutter / Stop-Stutter** | `stutter-stop-stutter` | Jerky stop-start motion. ⚠️ no dialogue | jerky stop-start stutter motion |
| **Boomerang** | `boomerang` | Action plays forward then backward in a loop. ⚠️ no dialogue | boomerang loop, forward then backward |
| **Infinite Loop** | `infinite-loop` | Seamless loop where the end matches the start. | seamless infinite loop, last frame matching the first |
| **Stop Motion** | `stop-motion` | Frame-by-frame animated movement. ⚠️ no dialogue | stop-motion animation, frame-by-frame movement |
| **Low Shutter** | `low-shutter` | Slow shutter for dreamy trails and smeared motion. | slow-shutter look with dreamy motion trails |
| **Timelapse Glam** | `timelapse-glam` | Fast time-lapse of a glamour transformation (make-up, styling). ⚠️ no dialogue | time-lapse of a glamour transformation, make-up and styling completing rapidly |
| **Timelapse Human** | `timelapse-human` | Crowds or people moving rapidly around a still subject. ⚠️ no dialogue | time-lapse of crowds rushing past a still figure |
| **Timelapse Landscape** | `timelapse-landscape` | Clouds, light and shadows racing over a landscape. ⚠️ no dialogue | landscape time-lapse with racing clouds and shifting light |
| **Frozen in Motion** | `frozen-in-motion` | Subject captured mid-action, crisp and still. ⚠️ no dialogue | subject frozen crisply in mid-motion |
| **Moonwalk** | `moonwalk` | A person glides backward with an upright torso, sliding feet, heels never lifting. | the person glides smoothly backward in a moonwalk, upright torso, feet sliding |

## In-Camera and Optical Effects (57)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Lens Flare** | `lens-flare` | Light hitting the lens creates streaks and orbs. | natural lens flare from the light source |
| **Anamorphic Flare** | `anamorphic-flare` | Long horizontal blue streak flares. | long horizontal anamorphic lens flares |
| **Halation** | `halation` | Red-orange glow bleeding around bright highlights, like film. | film halation, warm glow bleeding around bright highlights |
| **Film Grain** | `film-grain` | Organic texture of film stock. | fine organic film grain |
| **Bokeh** | `bokeh` | Soft out-of-focus light orbs in the background. | creamy bokeh of background lights |
| **Double Exposure** | `double-exposure` | Two images layered translucently. | double exposure blending the face with a landscape |
| **Rack Focus** | `rack-focus` | Focus shifts from one plane to another during the shot. | rack focus shifting from the foreground object to the face behind it |
| **Shallow Focus** | `shallow-focus` | Very thin plane of focus; background melts away. | shallow depth of field, background softly blurred |
| **Deep Focus** | `deep-focus` | Everything from near to far is sharp. | deep focus, foreground and background both sharp |
| **Forced Perspective** | `forced-perspective` | Scale illusion from object placement and distance. | forced perspective making the near object appear giant |
| **Light Leak** | `light-leak` | Warm orange-red bleeds of light like leaky film. | warm analog light leaks bleeding across the frame |
| **Vignette** | `vignette` | Darkened frame edges drawing focus inward. | subtle dark vignette around the frame edges |
| **Chromatic Aberration** | `chromatic-aberration` | Colour fringing at high-contrast edges. | chromatic aberration with colour fringing at the edges |
| **Infrared** | `infrared` | False-colour infrared look: white foliage, dark skies. | infrared photography look, white foliage and dark sky |
| **Night Vision** | `night-vision` | Green-tinted amplified-light image. | green night-vision camera look with noise |
| **Thermal** | `thermal` | Heat-map false colours. | thermal camera heat-map false colours |
| **Slit-Scan** | `slit-scan` | Streaked, time-smeared image from scanning lines. | slit-scan effect stretching the image into streaks |
| **Kaleidoscope** | `kaleidoscope` | Mirrored repeating segments. | kaleidoscope mirror effect |
| **Light Flash** | `light-flash` | Brief burst of white light (flash, lightning, transition). | a sudden bright flash of white light |
| **Projections** | `projections` | Images projected onto faces, bodies or walls. | images projected across the subject's face and the wall |
| **Morph** | `morph` | One shape or face smoothly becomes another. | the subject smoothly morphs into another form |
| **Altered State** | `altered-state` | Distorted, swaying perception (drunk, drugged, dizzy). | woozy altered-state distortion, swaying and smeared perception |
| **Anthropo** | `anthropo` | An object or animal framed and staged like a human actor with will and reactions. | the object is framed like a human actor, with its own reactions and eyeline |
| **Cinemagraph** | `cinemagraph` | Still image where only one element moves. | cinemagraph: the scene is frozen except for one moving element |
| **Collage** | `collage` | Mixed cut-out images assembled on screen. | collage of cut-out photographic elements |
| **Datamosh** | `datamosh` | Glitched compression where frames melt into each other. | datamosh glitch, pixels from one frame smearing into the next |
| **Diorama** | `diorama` | World looks like a miniature model set. | miniature diorama look |
| **Distortions** | `distortions` | Warped, stretched or rippled imagery. | warping ripple distortions across the image |
| **Duplication** | `duplication` | Multiple copies of the same subject in frame. | multiple identical copies of the subject in the same frame |
| **Echo Print** | `echo-print` | Trailing ghost copies of a moving subject. | echo trails of ghost copies following the moving subject |
| **Feedback** | `feedback` | Video-feedback tunnel of repeating images. | video feedback tunnel of repeating frames |
| **Floating UI** | `floating-ui` | Holographic interface elements floating in space. | holographic interface panels floating in the air |
| **Focal Shift** | `focal-shift` | Focus breathes or drifts to change emphasis. | focus drifting gently between subjects |
| **Generative** | `generative` | Evolving algorithmic patterns and forms. | evolving generative patterns flowing through the scene |
| **Levitation** | `levitation` | Subject or objects float in the air. | the subject levitates gently above the ground |
| **Masking** | `masking` | Parts of the image revealed or hidden by shapes. | graphic mask shapes revealing parts of the image |
| **Mixed Media** | `mixed-media` | Live action combined with drawn or painted elements. | live action mixed with hand-drawn animated elements |
| **Morphing** | `morphing` | Continuous transformation between forms. | continuous morphing transformation between forms |
| **Object Portal** | `object-portal` | An object opens into a doorway to another world. | the object opens into a glowing portal to another world |
| **Photogrammetry** | `photogrammetry` | Scanned 3D-model look, point clouds and meshes. | photogrammetry scan look, the scene rendered as a 3D point cloud |
| **Ratio Switch** | `ratio-switch` | Aspect ratio changes mid-shot (e.g. widening to cinemascope). | the aspect ratio expands mid-shot from narrow to widescreen |
| **Scale Shift** | `scale-shift` | Subject grows or shrinks relative to the world. | the subject shrinks dramatically relative to the world |
| **Shadow Box** | `shadow-box` | Layered cut-paper depth like a lit shadow box. | layered shadow-box depth, flat planes lit from behind |
| **Transformation** | `transformation` | Subject changes appearance or form on screen. | the subject transforms into a new form on screen |
| **Typography** | `typography` | Kinetic or physical text integrated into the scene. | bold kinetic typography integrated into the scene |
| **Wigglegram** | `wigglegram` | Stereo frames alternating for a jittery 3D effect. | wigglegram 3D effect, alternating viewpoints jittering |
| **X-Ray** | `x-ray` | See-through skeletal or internal view. | X-ray view revealing the skeleton inside |
| **Zoetrope** | `zoetrope` | Looping animation like a spinning zoetrope. | zoetrope-style looping animation |
| **Focus Change** | `focus-change` | Focus pulls to reveal a new subject. | focus pulls to reveal a new subject in the frame |
| **Floating Fall** | `floating-fall` | Slow, weightless drifting fall. | a slow weightless floating fall |
| **Smash and Grab** | `smash-and-grab` | Shaky close handheld of a sudden theft: glass breaks toward lens, quick grab and escape. ⚠️ no dialogue | shaky close handheld as glass shatters toward the lens and a hand grabs and escapes, strobing light freezing the shards |
| **Cyclope** | `cyclope` | Extreme fisheye with the subject pressed close, like one giant staring eye. | extreme fisheye close to the lens inside a circular mask, the subject bulging like one giant staring eye |
| **Particles** | `particles` | Floating dust, sparks or magic particles. | glowing particles drifting through the air |
| **Argus** | `argus` | The frame fills with many physical eyes on a body, creature or city. | dozens of physical watching eyes covering the surfaces |
| **Sticker Peel** | `sticker-peel` | Part of the image peels away like a sticker. | the image peels away like a sticker revealing another layer |
| **Selfie Twin** | `selfie-twin` | Same person twice in a wide, arm's-length selfie frame. | arm's-length wide selfie with the same person appearing twice, one copy closer to the lens |
| **Bubbles** | `bubbles` | Bubbles float through or encase the scene. | iridescent bubbles floating through the scene |

## Editing and Transitions (23)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Match Cut** | `match-cut` | Cut between two shots linked by similar shape, action or idea. | match cut |
| **Graphic Match** | `graphic-match` | Cut matched on shape or composition. | graphic match cut on a matching shape |
| **Match on Action** | `match-on-action` | Cut during a movement so it continues seamlessly. | cut on action, the movement continuing into the next shot |
| **Jump Cut** | `jump-cut` | Abrupt jump forward in time within the same framing. | jump cut, abrupt time skip within the same framing |
| **Smash Cut** | `smash-cut` | Sudden jarring cut from one scene to a contrasting one. | smash cut to a sharply contrasting scene |
| **Dissolve** | `dissolve` | One shot fades into the next. | slow dissolve into the next shot |
| **Fade In / Fade Out** | `fade-in-fade-out` | Image fades from or to black. | fade to black |
| **Wipe** | `wipe` | One shot pushes the other off the screen. | wipe transition |
| **Iris** | `iris` | Circular closing or opening of the frame. | iris closing in on the subject |
| **Cross-Cutting** | `cross-cutting` | Alternating between simultaneous actions in different places. | cross-cutting between two simultaneous actions |
| **Split Screen** | `split-screen` | Two or more images side by side. | split screen showing both locations at once |
| **Montage** | `montage` | Series of short shots compressing time or ideas. | rapid montage of short shots |
| **Axial Cut** | `axial-cut` | Cut straight in or out along the camera axis. | axial cut straight in along the lens axis |
| **Invisible Cut** | `invisible-cut` | Hidden cut through darkness, a wipe-by or whip so the shot seems continuous. | invisible cut hidden in a passing dark foreground |
| **J-Cut / L-Cut (Visual Setup)** | `j-cut-l-cut-visual-setup` | Sound leads or trails the picture across a cut. | audio of the next scene begins before the picture cuts |
| **Crash Cut** | `crash-cut` | Instant cut on a loud moment for shock. | crash cut on the impact |
| **Flash Cut** | `flash-cut` | Very brief inserted frames, like a flashback or memory flash. | split-second flash cut of a memory |
| **Match Motion** | `match-motion` | Movement in one shot continues in the next shot's motion. | motion continues seamlessly across the cut |
| **Match Split** | `match-split` | Two panes shown together with a line or movement running unbroken across the seam. | two side-by-side panes with the horizon line continuing unbroken across the seam |
| **Quick Cuts** | `quick-cuts` | Rapid succession of short shots for energy. | rapid quick cuts |
| **Set Transition** | `set-transition` | Camera keeps moving while the set itself transforms into a new location. | the camera keeps moving while the walls slide away and the set transforms into a new location |
| **Transitions** | `transitions` | Any creative device linking two shots or scenes. | creative transition linking the two scenes |
| **Fragments** | `fragments` | An action shown only through partial shots (hands, reaction, aftermath), never the key contact. | the action shown only in fragments: a hand, a reaction, the aftermath, never the moment of contact |

## Atmosphere and Weather (13)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Rain** | `rain` | Falling rain, best backlit so drops read. | heavy rain, backlit so every drop catches the light |
| **Fog** | `fog` | Dense fog reducing visibility. | dense fog swallowing the background |
| **Mist** | `mist` | Light low-lying mist. | light mist hanging low over the ground |
| **Atmospheric Haze** | `atmospheric-haze` | Thin haze that softens and reveals light beams. | thin atmospheric haze softening the light |
| **Smoke** | `smoke` | Drifting smoke in the scene. | drifting smoke curling through the light |
| **Dust Motes** | `dust-motes` | Dust particles floating in a beam of light. | dust motes floating in the beam of light |
| **Steam** | `steam` | Rising steam from food, vents or bodies. | steam rising into the light |
| **Snow** | `snow` | Falling or settled snow. | snow falling softly |
| **Wet-Down** | `wet-down` | Streets or surfaces wet for reflections. | wet streets reflecting the lights |
| **Sparks and Embers** | `sparks-and-embers` | Flying sparks or glowing embers. | sparks and glowing embers drifting upward |
| **Dust and Sand** | `dust-and-sand` | Blowing dust or sand (harmattan, desert). | blowing dust and sand in the wind |
| **Underwater** | `underwater` | Scene beneath water with caustics and floating motion. | underwater, rippling caustic light and floating movement |
| **Ocean** | `ocean` | Sea surface, waves and spray. | rolling ocean waves and sea spray |

## Genre Looks (27)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Film Noir** | `film-noir` | 1940s black-and-white crime: hard shadows, venetian blinds, fatalism. | classic film noir, black-and-white, hard shadows and venetian-blind light |
| **Neo-Noir** | `neo-noir` | Modern noir in colour: neon, rain, moral murk. | neo-noir, neon-lit rainy streets, deep shadows |
| **German Expressionism** | `german-expressionism` | Distorted sets, stark shadows, psychological horror. | German Expressionist style, angular distorted sets and stark painted shadows |
| **Giallo** | `giallo` | Italian thriller: saturated reds and blues, stylised suspense. | giallo style, saturated red and blue lighting, stylised suspense |
| **Spaghetti Western** | `spaghetti-western` | Extreme close-ups of eyes, vast wides, sun-bleached dust. | spaghetti western style, extreme close-ups of squinting eyes and sun-bleached vistas |
| **Found Footage** | `found-footage` | Amateur in-world camera, shaky and raw. | found-footage look, shaky handheld consumer camera |
| **Cinéma Vérité** | `cinema-verite` | Observational, unstaged documentary realism. | cinéma vérité, observational handheld realism |
| **French New Wave** | `french-new-wave` | Playful jump cuts, natural light, street shooting. | French New Wave style, natural light, handheld street shooting |
| **Wuxia** | `wuxia` | Graceful martial-arts fantasy with flowing fabric and flight. | wuxia style, graceful wire-work combat and flowing robes |
| **Tech Noir** | `tech-noir` | Dark sci-fi noir with technology and neon. | tech-noir, dark futuristic streets and glowing screens |
| **Southern Gothic** | `southern-gothic` | Decaying rural grandeur, heat and dread. | Southern Gothic, decaying mansion, humid heat and dread |
| **Cosmic Horror** | `cosmic-horror` | Vast incomprehensible scale and dread. | cosmic horror, vast incomprehensible shapes looming in the sky |
| **Vaporwave** | `vaporwave` | Retro-digital pastel pinks, purples and glitch nostalgia. | vaporwave aesthetic, pastel pink and purple, retro digital glitch |
| **Documentary** | `documentary` | Real-world, unvarnished look. | documentary realism |
| **Blockbuster Gloss** | `blockbuster-gloss` | Polished big-budget sheen, epic scale. | glossy blockbuster look, epic scale and polished highlights |
| **Arthouse** | `arthouse` | Contemplative, composed, unconventional. | arthouse style, contemplative composed frames |
| **Animation** | `animation` | Animated rather than live-action. | animated style |
| **BTS** | `bts` | Behind-the-scenes look showing crew and gear. | behind-the-scenes look, crew and lights visible |
| **Dreamcore** | `dreamcore` | Soft, eerie, nostalgic dreamlike spaces. | dreamcore, soft eerie nostalgic dreamlike space |
| **Dystopian** | `dystopian` | Oppressive, decayed future world. | dystopian world, oppressive concrete and decay |
| **Magical Realism** | `magical-realism` | Ordinary reality with quietly impossible elements. | magical realism, an ordinary scene with one quietly impossible element |
| **Maximalism** | `maximalism` | Dense, colourful, overflowing frames. | maximalist frame dense with colour, pattern and objects |
| **Photography** | `photography` | Still-photo aesthetic in motion. | still-photography aesthetic |
| **Pixel Art** | `pixel-art` | Low-resolution pixel graphics. | pixel-art style, low-resolution blocky pixels |
| **Stylistic Suck** | `stylistic-suck` | Deliberately amateurish, low-budget aesthetic used as style. | deliberately amateurish low-budget aesthetic used as style |
| **Video Game** | `video-game` | Looks like gameplay footage or a game cutscene. | video-game look, third-person gameplay camera and UI-like framing |
| **Weirdcore** | `weirdcore` | Unsettling, surreal, low-fi internet aesthetic. | weirdcore, unsettling surreal low-fi imagery |

## Viral Looks (44)

| Technique | id | What it is | Prompt phrase |
|---|---|---|---|
| **Agamemnon** | `agamemnon` | Mythic tragic portrait lit to look cast in antique bronze: hard side or back sun, warm bronze bounce, dusky sky. | the figure lit like an antique bronze statue: hard sidelight, warm bronze bounce, ominous dusky sky, locked-off 35-50mm at eye level |
| **Ink Riot** | `ink-riot` | Sharp portrait surrounded by swirling, dripping, bursting ink in the air. | black and coloured ink swirls, drips and bursts through the air around a sharp, steady face, practical lamp key light |
| **Fallen Angel** | `fallen-angel` | Low-key portrait in a church nave or cliff, a hard dusty shaft of light; wings only suggested. | low-key portrait in a church nave lit by a hard dusty shaft from a high window, wings only suggested by torn pale fabric and shadow |
| **Fairytale Castle** † | `fairytale-castle` | Storybook castle setting with soft magical light. | storybook fairytale castle with soft magical light and drifting sparkles |
| **Comic** † | `comic` | Comic-book panel look with inked lines and halftone colour. | comic-book look with bold inked outlines and halftone colour |
| **Cold Vision** | `cold-vision` | Either a frozen blue world with visible breath and ice, or a thermal false-colour overlay; predatory mood. | frozen cold-blue world, visible breath and ice, harsh winter light, tense hunting mood |
| **Casual Monster Slayer** | `casual-monster-slayer` | Ordinary person handles a dragon or monster like a routine errand; flat everyday light, deadpan comedy. | an ordinary person in everyday clothes casually handles a monster like a routine errand, flat everyday light, documentary 35mm framing, deadpan |
| **Mighty Fighter** † | `mighty-fighter` | Heroic fighter pose with dramatic action energy. | heroic fighter in a powerful stance, dramatic rim light and kicked-up dust |
| **Canvas** † | `canvas` | The scene looks painted on textured canvas. | the scene rendered as a painting on textured canvas |
| **Pigeons** | `pigeons` | Steady person in a plaza as a dense flock of pigeons erupts around them. | a dense flock of pigeons erupts around a still person in a city plaza, wings filling the frame, low wide 24-35mm, hard sunlight |
| **Superstar** | `superstar` | Polished cover-style glamour portrait with spotlight confidence. | polished cover-style portrait at 85mm, soft flattering key, bright catchlights, hints of a flash wall behind |
| **Pearl Earring** † | `pearl-earring` | Dutch Golden Age portrait look: dark background, soft window light, a turn of the head over the shoulder. | Dutch Golden Age portrait style: dark background, soft north-window light, the subject glancing back over the shoulder |
| **LSD** | `lsd` | Hallucinatory trails, ghosted edges, over-saturated practicals and rippling walls around a readable person. | light trails and ghosted edges, over-saturated coloured practicals, walls rippling, the person still readable |
| **Blue Depth** | `blue-depth` | Depth turns into deepening cyan; a small figure against a blue gradient. | distance sinks into deepening cyan while near elements stay pale, a small figure against the blue gradient |
| **Knight's Diary** | `knights-diary` | Gritty medieval-manuscript look: gold-leaf highlights, worn iron, mud-stained cloth, weary face. | medieval manuscript look with gold-leaf highlights, worn iron and mud-stained cloth, locked-off eye-level 35-50mm, somber earthy mood |
| **2000s Paparazzi** † | `2000s-paparazzi` | Early-2000s tabloid snapshot: harsh on-camera flash, red-eye warmth, candid grab. | 2000s paparazzi snapshot, harsh direct on-camera flash, candid grabbed moment |
| **Dolphin Ride** † | `dolphin-ride` | The subject rides a dolphin through the sea. | the subject rides on a dolphin's back skimming through sparkling sea |
| **Multiverse** † | `multiverse` | Many versions of the subject across different worlds or styles. | multiple versions of the subject across different worlds, splitting and repeating |
| **Skatedog** † | `skatedog` | A dog riding a skateboard. | a dog riding a skateboard down the street, low tracking camera |
| **Sketch** † | `sketch` | Pencil-sketch drawing look. | the scene rendered as a pencil sketch |
| **Monet Muse** † | `monet-muse` | Impressionist painting look with dappled brushwork. | impressionist painting look with soft dappled brushstrokes |
| **Akrill** | `akrill` | Subject coated in thick glossy plastic-like paint with ridges and poster edges; pop and playful. | the subject coated in thick glossy acrylic-like paint with raised ridges and saturated poster colours, hard key catching wet highlights |
| **Magazine** † | `magazine` | Fashion magazine cover or editorial look. | high-fashion magazine editorial look |
| **Lost in a Book** † | `lost-in-a-book` | The subject inside the pages of a book or a paper world. | the subject wandering inside the pages of an open book |
| **Penguin Ride** † | `penguin-ride` | The subject rides a penguin across ice. | the subject rides a penguin sliding across the ice |
| **3D Render** † | `3d-render` | Clean CGI render look. | clean 3D-render look |
| **Action Figure** † | `action-figure` | The subject as a plastic action figure in packaging. | the subject as a plastic action figure inside blister packaging |
| **Orbital Presence** | `orbital-presence` | Small figure floating in black space above a curved planet, harsh unfiltered sunlight. | a small figure floating in black space above a curved planet, harsh unfiltered sunlight, wide locked-off shot |
| **Acid** † | `acid` | Acid-bright, psychedelic neon colours. | acid-bright psychedelic neon colours |
| **Noir** † | `noir` | Stylised black-and-white noir portrait. | stylised black-and-white noir portrait with hard shadow |
| **Race Track** † | `race-track` | High-speed motorsport look on a race track. | high-speed race-track action, low camera, motion-blurred tarmac |
| **Flash Comic** † | `flash-comic` | Speed-line comic look with bold flashes. | comic-book speed lines and bold flash bursts |
| **Paper** † | `paper` | The world made of folded and cut paper. | the world made of folded and cut paper |
| **Random Glow** | `random-glow` | Sharp face while irregular coloured glowing orbs and analog light leaks drift across frame. | irregular coloured glowing orbs and analog light leaks drift across a static frame, the face sharp and readable |
| **Toxic** | `toxic` | Sickly green-yellow haze over wet industrial ground, fumes backlit as visible poison. | sickly green and yellow haze over wet industrial ground, backlit fumes, a figure in frame, locked-off 35mm |
| **Broken Mirror** † | `broken-mirror` | The subject seen in fractured mirror shards. | the subject reflected across fractured mirror shards |
| **Hand Paint** † | `hand-paint` | Hand-painted look with visible brushwork. | hand-painted look with visible brushwork |
| **Lava** † | `lava` | Molten lava surroundings with glowing orange heat. | glowing molten lava, orange heat light and rising embers |
| **Marble** † | `marble` | The subject as a carved marble statue. | the subject as a carved white marble statue |
| **Modern** | `modern` | Sparse architecture-first frame: a tiny figure among glass planes, hard daylight, grey palette. | a single small figure dwarfed by glass planes in an empty modern space, hard daylight, restrained grey palette, locked-off 35mm |
| **Puffin Ride** † | `puffin-ride` | The subject rides a puffin over the sea cliffs. | the subject rides a puffin flying over sea cliffs |
| **Origami** † | `origami` | Subjects and world folded from paper. | everything folded from origami paper |
| **Two Color** † | `two-color` | Image reduced to two colours. | two-colour duotone image |
| **Ultraviolet** † | `ultraviolet` | UV blacklight glow with fluorescent colours. | ultraviolet blacklight glow, fluorescent colours |
