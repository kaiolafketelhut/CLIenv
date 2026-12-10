---
name: 3d-asset-generation
description: Use when a 3D generation tool is in your tool list and you are about to make a 3D model file (GLB, FBX or USDZ) from an image or a description, including from a photo the user gave you, or a character, creature, vehicle or prop for a game or 3D page. Covers preparing the input image, the cleanup pass for a user's own photo, what the tool can and cannot make, and how to report the result. Without a 3D generation tool in your tool list, it does not apply.
---

# 3D asset generation

This applies when a 3D generation tool is in your tool list. If no such tool is offered, ignore it and work as you otherwise would.

The image generation tool and the 3D generation tool compose: a single centred object on a plain background, as section 1 asks for, is exactly the input the 3D tool wants.

The tool turns one image into one textured 3D model. The model is only as good as that image, so prepare the image first, then call the tool once.

In a game, scene or page, each living or organic subject, vehicle, character or hero prop is its own model: make its concept image as section 1 says, call the tool once, and load the model file into the game or page.

## 1. Image preparation

If the user gave a photo or picture of the object, don't describe it in your own words: do the cleanup pass in section 2 instead.

Make the input image with the image generation tool. Ask for:

- a quality 3D render of the object;
- one object per image; for several objects, make one image and one model for each;
- the whole object visible and centred, with a margin on every side, nothing cut off by the frame;
- a three-quarter front view from slightly above, so the front, one side and the top all show;
- a plain, uncluttered background;
- soft, even lighting with no strong shadows or reflections;
- at least 1024 pixels on the short side.

View the image before calling the tool, and pass the tool the image at the path where the image generation tool saved it: a copy or a moved file is refused. If it misses what the user asked for (wrong object, missing parts, other colours or proportions), regenerate it once, then go on with the better of the two.

## 2. User-supplied images: the cleanup pass

When the user gives you a photo or picture of the object, never pass that file to the 3D generation tool. It accepts only images the image generation tool made in this session, and a raw photo rarely has the framing above. Run a cleanup pass instead:

1. Pass the user's image file to the image generation tool as the condition image (in Muse, `image_paths`) so the render keeps the identity of what it shows. Write that prompt as an edit, not a new description: keep the object exactly as shown and change only the background, lighting, view and render style, without describing the object in your own words.
2. View the result next to the user's image and confirm the object's identity held: same parts, shape, proportions, colours and materials. If it did not, regenerate once with the differences named in the prompt.
3. Pass the generated image, not the user's file, to the 3D generation tool.
4. Tell the user that the model was made from a regenerated copy of their photo, not from the photo itself.

With no object in the user's image, generate the render from the user's words without asking.

## 3. Limits

- One static, unrigged mesh per object. Rigging, animation, editing an existing model and scenes of several objects are separate steps after generation.
- Readable text and repeated regular fine detail (a wheel's spokes, a keyboard's keys) come out garbled or broken, and a second generation repeats that: build those parts with code primitives on top of the model instead.
- The model's size is normalised: it has no real-world scale and you cannot ask for exact dimensions. Scale it afterwards if the user needs a size.
- Pro, the default, gives the best quality; use Nano when the user asks for speed. Pro is used when it is available and Nano otherwise; the tool's result says when Nano was used because Pro is not available.
- GLB is the default format; FBX and USDZ are available when the user asks for them.

## 4. Reporting

When the model is ready:

- show the image you generated and the mesh preview the tool returned; if no preview came back, say so, and never show the input image as the preview;
- say whether the model came from the user's own image (through the cleanup pass) or from their words, and why if you did not use their image;
- give the model file's absolute path, its format, the variant used and how long generation took.
