---
name: youtube-ai-video-prompt-templates
description: YouTube & Gece Lore 5-pillar physics-compliant video prompt templates, aperture rules, and optical presets.
---

# YouTube AI Video Prompt & Physics Architecture Templates

This skill integrates LobsterLead and AIÜrünler methodologies into our YouTube video essay/shorts production process, using physics-aware modular video prompt engines.

AI video models (Wan 2.2, Kling, Luma, Runway, etc.) cannot generate real-world physics on their own. For example, "spill coffee" results in liquid pouring from a closed porcelain pitcher, or "drop a gun" results in the gun floating in the air due to missing physical geometry and state in the prompt.

## 1. Reasons for Prompt Failures and Physics Solution Rules

1. **Aperture & State Rule:**
   - *Error:* Simply mentioning "jug" or "coffee pot" leads to a closed porcelain pitcher being drawn; the video model pours liquid inside the closed porcelain.
   - *Rule:* Clearly specify the object as "open-top pitcher with wide open spout, no lid, visible open mouth" if liquid is to pour.
2. **Center of Mass & Collision Rule:**
   - *Error:* Saying "gun falls" is insufficient; the model might drop the gun vertically.
   - *Rule:* Describe the final physical state of the action: "Gun hits metal grating, bounces slightly, settles completely flat on its side."
3. **Abstract Quality Poisoning:**
   - Words like "beautiful," "impactful," "awesome" diffuse the computation power of diffusion. Use specific details and millimeters instead: "45-degree tilt," "constant 24 fps stop-motion rhythm," "35mm lens."

## 2. Standard 5-Layer YouTube Video Prompt Formula

Each video prompt must consist of these 5 layers:

$$\text{Prompt} = [\text{Subject and Physical State}] + [\text{Physical Action and Mechanical Constraints}] + [\text{Timing and Speed}] + [\text{Camera and Lens}] + [\text{Lighting, Texture, and Constraints}]$$

## 3. Verified YouTube Template Library

### TEMPLATE 1: Miniature & Stop-Motion Handcrafted Single Shot (Liquid & Object Cycle)
*Usage:* Handcrafted doll, charming barista, craft animations, calming story videos.

```text
Create a [SURE] second handcrafted stop-motion single shot video.
Original miniature doll [CHARACTER/TOY], wearing [APRON_COLOR] apron behind a rustic wooden counter.
Physical State: The character holds an open-top ceramic pitcher with a wide open pouring spout and NO LID.
Single Action: The character gently tilts the open pitcher at 45 degrees, dark coffee streams smoothly from the open spout into the small ceramic cup obeying gravity, no liquid through solid surfaces, then carefully returns the pitcher upright on the counter.
Timing and Speed: [Specify timing and speed if needed]
Camera and Lens: [Specify camera and lens if needed]
Lighting and Texture: [Specify lighting and texture if needed]
Constraints: [Specify constraints if needed]
```

### TEMPLATE 2: Wide Shot / Lore Opening
*Usage:* Broad landscape, atmospheric opening shots.

```text
Create a [SURE] second wide shot / lore opening video.
Location: [Specify location]
Camera and Lens: 35mm anamorphic lens, horizontal blue flare, deep focus, slow controlled dolly-forward at constant speed.
Lighting: [Specify lighting if needed]
Texture: [Specify texture if needed]
Constraints: [Specify constraints if needed]
```

### TEMPLATE 3: Seamless Loop Landscape / Ambient
*Usage:* Lo-Fi music background, sleep lore videos, endless flowing background.

```text
Create a [SURE] second seamless loop video of [LOCATION].
Camera: Fixed tripod.
Movement: Only natural environmental loop (light breeze in leaves, microscopic waves on water surface, slow smoke rising from feet).
Physics Rule: The water level and smoke direction in the first frame must match the last frame pixel by pixel; no jump should be felt when the video loops.
Lighting: Constant homogeneous evening light, fixed Kelvin value.
```

### TEMPLATE 4: Character-Focused Absurd / Reaction Shot
*Usage:* YouTube Shorts, TikTok viral videos, surprising insect/bird scenarios.

```text
Create an original [CHARACTER - e.g., tie-wearing tiny fictional bathroom fly / fedora-wearing sparrow] reaction shot.
Location: [MINIATURE LOCATION]. Unexpected Object: [OBJECT IN FRONT].
Action and Timing:
- 0-2 seconds: Character looks at the object, examines it motionlessly.
- 2-4 seconds: Briefly stops, eyes widen, antennas/ears slightly straighten (surprise).
- 4-6 seconds: Looks directly at the camera with a single clear gaze.
Camera: Fixed gaze macro lens, soft depth of field.
Constraints: No transformation into a monster, mouth opening, speech bubble, or shake. The character's body color and clothing should not change from the original reference.
```

### TEMPLATE 5: Perfect Loop (Seamless Loop Landscape / Ambient)
*Usage:* Lo-Fi music background, sleep lore videos, endless flowing background.

```text
Create a [LOCATION] landscape [SURE] second seamless loop video.
Camera: Fixed tripod.
Movement: Only natural environmental loop (light breeze in leaves, microscopic waves on water surface, slow smoke rising from feet).
Physics Rule: The water level and smoke direction in the first frame must match the last frame pixel by pixel; no jump should be felt when the video loops.
Lighting: Constant homogeneous evening light, fixed Kelvin value.
```

## 4. Negative Prompt Cleaning Protocol (Standard to Avoid Overloading the Model)

In video diffusion models (especially Wan 2.2 and Kling), adding dozens of conflicting words to the negative box distracts the engine. The standard negative kit should only include

> For complete details and examples, read `references/full_reference.md`.

## 5. Algorithm Director & 28-Style Visual Library (Mandatory Pre-Prompt Workflow)

Before writing scene prompts for any YouTube Long-Form (`16:9`), Shorts/Reels (`9:16`), or Story (`@gecelore` / `@dalamanairportsuites`), load `references/style-library-23.md` and run the 3-step director flow:
1. **Algorithm & Audience Analysis** (platform timing, `25–38s` Infinite Loop vs `8–15m` `25/25/50` Hybrid ratio, DM Share / Pivot / `Kaynak:` check).
2. **28-Style Library Selection (`TARZ-01` – `TARZ-28`, 5 Categories):** Propose 2–3 best-fit styles (max 2-style hybrid per video; never repeat the same style back-to-back on the same channel) mapped to our `$0` local **FreeVideo (`MiniMax H3` + `Qwen-Image-2.1` + `ACE-Step 1.5`)**, **Remotion**, and **Blender 5.3** engines.
3. **Hybrid Shot Table Output:** Tag every scene as `[FREEVIDEO-T2VA]`, `[QWEN-IMG + I2VA]`, `[REMOTION]`, or `[ARŞİV]`, include `center-framed, safe zone composition` for `9:16`, lock `no text, no subtitles, no watermarks, no logos`, and append FreeVideo `overall_soundscape` / `ACE-Step` audio cues.
4. **Reference-Image (I2VA) Prompts:** Write FreeVideo image-to-video prompts with `references/freevideo-reference-image-template.md` (image carries identity/style; prompt only describes motion, camera, sound). Verified pilot: `pilot_clay_watchman.mp4` (Qwen anchor `1m28s` + 5s I2VA `~6m`, character consistent).

