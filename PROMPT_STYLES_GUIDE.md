# Prompt Styles Guide

## Overview
The Image Combiner now supports 3 pre-configured prompt styles plus a custom option for AI-powered image combination using Gemini 2.5 Flash Image.

## Available Prompt Styles

### 1. Product Photography
**Use Case:** Perfect for creating clean, professional product shots for e-commerce, advertising, or branding.

**Parameters:**
- **Product Description:** Description of the subject/product
- **Background Surface:** The surface the product sits on
- **Lighting Setup:** Type of lighting (e.g., three-point softbox, ring light)
- **Lighting Purpose:** What the lighting achieves
- **Camera Angle:** The angle of the shot (e.g., elevated, eye-level)
- **Feature to Showcase:** What aspect to highlight
- **Focus Detail:** Key detail to focus on
- **Aspect Ratio:** Desired aspect ratio

**Generated Prompt Template:**
```
A high-resolution, studio-lit product photograph of [product description] 
on [background surface]. The lighting is a [lighting setup] to [lighting purpose]. 
The camera angle is a [camera angle] to showcase [feature]. 
Ultra-realistic, with sharp focus on [key detail]. [aspect ratio].
```

**Example:**
- Product Description: "modern wireless earbuds"
- Background Surface: "marble countertop"
- Lighting Setup: "ring light with soft diffuser"
- Lighting Purpose: "eliminate shadows and create even illumination"
- Camera Angle: "45-degree elevated angle"
- Feature: "the sleek design and premium finish"
- Focus Detail: "the metallic charging case"
- Aspect Ratio: "4:3 aspect ratio"

---

### 2. Photorealistic Portrait
**Use Case:** For realistic images using photography terms. Mentions camera angles, lens types, lighting, and fine details for photorealistic results.

**Parameters:**
- **Shot Type:** Type of shot (e.g., medium shot, close-up, full body)
- **Subject:** Description of the subject
- **Action/Expression:** What the subject is doing or expressing
- **Environment:** Setting of the scene
- **Lighting Description:** How the scene is lit
- **Mood:** Atmosphere to create
- **Camera/Lens Details:** Camera and lens specifications
- **Key Textures:** Important textures to emphasize
- **Aspect Ratio:** Desired aspect ratio

**Generated Prompt Template:**
```
A photorealistic [shot type] of [subject], [action/expression], set in 
[environment]. The scene is illuminated by [lighting description], creating 
a [mood] atmosphere. Captured with a [camera/lens], emphasizing [textures]. 
The image should be in a [aspect ratio] format.
```

**Example:**
- Shot Type: "medium shot"
- Subject: "a professional businesswoman"
- Action/Expression: "smiling confidently at the camera"
- Environment: "a modern corporate office with glass walls"
- Lighting Description: "natural window light from the left side"
- Mood: "professional yet approachable"
- Camera/Lens: "full-frame DSLR with 85mm f/1.8 lens"
- Textures: "fabric of the blazer, skin tones, and office materials"
- Aspect Ratio: "16:9"

---

### 3. Composite Scene
**Use Case:** Combines multiple images to create a new, composite scene. Perfect for product mockups or creative collages.

**Parameters:**
- **Element from Person Image:** What to take from the person/foreground image
- **Element from Background:** What to take from the background image
- **Final Scene Description:** Description of the final combined scene

**Generated Prompt Template:**
```
Create a new image by combining the elements from the provided images. 
Take [element1] and place it with/on [element2]. 
The final image should be a [final scene description].
```

**Example:**
- Element from Person Image: "the person in professional attire"
- Element from Background: "the sunset beach landscape"
- Final Scene: "seamless composition with the person naturally integrated into the beach scene, with realistic shadows and lighting that matches the golden hour atmosphere"

---

### 4. Custom
**Use Case:** For complete creative control with your own custom prompt.

**Parameter:**
- **Custom Combination Prompt:** Your fully custom prompt for image combination

**Example:**
```
Combine these images with cinematic lighting, creating a dramatic, 
high-contrast look similar to a movie poster. The person should have 
rim lighting from behind and fill light from the front. Add subtle 
color grading with teal shadows and warm highlights.
```

---

## How to Use

1. **Select a Prompt Style** from the dropdown menu in the Gemini AI Settings
2. **Fill in the parameters** that appear for your selected style
3. **Enable "Use Gemini 2.5 Flash Image AI Combination"**
4. **Upload your images** and click the combine/generate button

## Tips

- **Product Photography:** Works best with clean, well-lit product images
- **Photorealistic Portrait:** Describe lighting and camera details for more realistic results
- **Composite Scene:** Be specific about how elements should blend together
- **Custom:** Use photography terminology for best results (f-stops, ISO, lighting types, etc.)

## Default Values

The interface comes with sensible defaults for each parameter. You can:
- Use the defaults as-is for quick processing
- Modify individual parameters to customize the result
- Switch between styles to see different approaches

## Note on Aspect Ratios

Aspect ratio parameters are for guidance to the AI. The actual output dimensions will match the background image dimensions as configured in the image combiner settings.
