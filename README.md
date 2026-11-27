# JSON prompting: Tamil visuals

A reusable JSON prompt for a culturally specific scene: a Margazhi dawn in an early-20th-century Chettinad courtyard in Karaikudi. The template is [tamil_prompt.json](tamil_prompt.json); it separates setting, lighting, camera, palette, style, aspect ratio, avoid list, and motion into explicit fields.

## Visual variations

All three stills use the same scene and prompt structure. The change listed under each image is the only intended field change.

### Image 1 — base template

![Base scene: a woman draws a kolam in a Chettinad courtyard at blue-hour dawn](assets/image-1-base.png)

**Changed field:** none; this is the base template.

### Image 2 — warmer time of day

![Same scene at golden hour](assets/image-2-golden-hour.png)

**Changed field:** `setting.time_of_day` → `golden hour shortly after sunrise`.

### Image 3 — tighter composition

![Close-up of the kolam being drawn](assets/image-3-close-up.png)

**Changed field:** `camera.shot` → `close-up`. Lens and angle remain at 35mm and eye-level.

## Five-second motion clip

[Watch the five-second camera-move clip](assets/video-5s-camera-move.mp4).

**Motion fields:** the scene remains the base template; `motion.camera_move` is a slow push-in. `motion.subject_motion` is intentionally restrained: the subject holds the kolam-making pose. This clip is a camera-motion animatic rendered from the base still, rather than a generative image-to-video result; the available image tool in this session did not provide video generation.

## Use the template

Copy `tamil_prompt.json` into an image or video generation tool that accepts JSON, or paste the JSON as a plain-text prompt. For controlled comparisons, change one value at a time and preserve the other fields. For a video run, use the `motion` object and keep the place, era, subject, and visual style fixed.

The historical scene is an interpretive visual prompt, not a documentary claim about a particular household or person.
