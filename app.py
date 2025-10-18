"""
Gradio Interface for Image Combiner Application
"""

import gradio as gr
from PIL import Image
import os
from image_combiner import ImageCombiner


class ImageCombinerApp:
    """Gradio application for the Image Combiner."""
    
    def __init__(self):
        self.combiner = None
        
    def initialize_combiner(self, gemini_key: str):
        """Initialize the image combiner with API key."""
        if gemini_key:
            self.combiner = ImageCombiner(gemini_key)
            return "✅ API Key set successfully!"
        return "❌ Please enter a valid Gemini API key"
    
    def generate_prompt_from_template(self, style: str, custom_params: dict) -> str:
        """Generate combination prompt based on selected style template."""
        
        if style == "Product Photography":
            # Style 1: Product Photography
            product_desc = custom_params.get('product_description', 'the subject')
            bg_surface = custom_params.get('background_surface', 'a clean white surface')
            lighting_setup = custom_params.get('lighting_setup', 'three-point softbox setup')
            lighting_purpose = custom_params.get('lighting_purpose', 'eliminate shadows and highlight details')
            camera_angle = custom_params.get('camera_angle', 'slightly elevated angle')
            feature = custom_params.get('feature', 'the product features')
            key_detail = custom_params.get('key_detail', 'the product')
            aspect_ratio = custom_params.get('aspect_ratio', '4:3 aspect ratio')
            
            prompt = f"""Generate a high-resolution, studio-lit product photograph of {product_desc} 
on {bg_surface}. The lighting is a {lighting_setup} to {lighting_purpose}. 
The camera angle is a {camera_angle} to showcase {feature}. 
Ultra-realistic, with sharp focus on {key_detail}. {aspect_ratio}. 
Create a professional, cohesive image that looks like a real product photo shoot."""
            
        elif style == "Photorealistic Portrait":
            # Style 2: Photorealistic Portrait
            shot_type = custom_params.get('shot_type', 'medium shot')
            subject = custom_params.get('subject', 'a person')
            action = custom_params.get('action', 'looking at camera with a natural expression')
            environment = custom_params.get('environment', 'a modern indoor setting')
            lighting_desc = custom_params.get('lighting_description', 'natural window light from the side')
            mood = custom_params.get('mood', 'professional and welcoming')
            camera_lens = custom_params.get('camera_lens', 'full-frame camera with 50mm f/1.8 lens')
            textures = custom_params.get('textures', 'skin tones, clothing fabric, and background details')
            aspect_ratio = custom_params.get('aspect_ratio', '16:9')
            
            prompt = f"""Generate a photorealistic {shot_type} of {subject}, {action}, set in 
{environment}. The scene is illuminated by {lighting_desc}, creating a {mood} atmosphere. 
Captured with a {camera_lens}, emphasizing {textures}. 
The image should be in a {aspect_ratio} format. 
Create a unified, realistic photograph where the person appears naturally lit and positioned 
within the environment, as if taken in a single photo session."""
            
        elif style == "Composite Scene":
            # Style 3: Composite Scene
            element1 = custom_params.get('element1', 'the subject from the first image')
            element2 = custom_params.get('element2', 'the background from the second image')
            final_scene = custom_params.get('final_scene', 'seamless, professional composition with realistic lighting and shadows')
            
            prompt = f"""Generate a new image by combining the elements from the provided images. 
Take {element1} and place it within {element2}. 
The final image should be a {final_scene}. 
Do not simply overlay - generate a cohesive photograph where lighting, shadows, 
color temperature, and perspective all match naturally, as if captured in a single shot."""
            
        else:
            # Default/Custom
            prompt = custom_params.get('custom_prompt', '')
        
        return prompt.strip()
    
    def combine_with_prompt(self, person_image, background_prompt, 
                           prompt_style, custom_prompt_params, gemini_key):
        """Combine person image with AI-generated background."""
        try:
            if not gemini_key:
                return None, "❌ Please enter your Gemini API key"
            
            # Reinitialize combiner if key changed
            if not self.combiner or self.combiner.gemini_api_key != gemini_key:
                self.combiner = ImageCombiner(gemini_key)
            
            if person_image is None:
                return None, "❌ Please upload a person image"
            
            if not background_prompt:
                return None, "❌ Please enter a background prompt"
            
            # Convert numpy array to PIL Image if needed
            if hasattr(person_image, 'shape'):
                person_image = Image.fromarray(person_image)
            
            # Generate combination prompt from template
            combination_prompt = None
            if prompt_style != "Custom":
                combination_prompt = self.generate_prompt_from_template(prompt_style, custom_prompt_params)
            elif custom_prompt_params.get('custom_prompt'):
                combination_prompt = custom_prompt_params.get('custom_prompt')
            
            result = self.combiner.combine_with_prompt(
                person_image=person_image,
                background_prompt=background_prompt,
                combination_prompt=combination_prompt
            )
            
            style_info = f" with {prompt_style} style" if prompt_style != "Custom" else ""
            return result, f"✅ New image generated successfully using Gemini 2.5 Flash Image AI{style_info}!"
            
        except Exception as e:
            return None, f"❌ Error: {str(e)}"
    
    def combine_with_background(self, person_image, background_image,
                               prompt_style, custom_prompt_params, gemini_key):
        """Combine person image with provided background image."""
        try:
            if not gemini_key:
                return None, "❌ Please enter your Gemini API key"
            
            # Reinitialize combiner if key changed
            if not self.combiner or self.combiner.gemini_api_key != gemini_key:
                self.combiner = ImageCombiner(gemini_key)
            
            if person_image is None:
                return None, "❌ Please upload a person image"
            
            if background_image is None:
                return None, "❌ Please upload a background image"
            
            # Convert numpy arrays to PIL Images if needed
            if hasattr(person_image, 'shape'):
                person_image = Image.fromarray(person_image)
            if hasattr(background_image, 'shape'):
                background_image = Image.fromarray(background_image)
            
            # Generate combination prompt from template
            combination_prompt = None
            if prompt_style != "Custom":
                combination_prompt = self.generate_prompt_from_template(prompt_style, custom_prompt_params)
            elif custom_prompt_params.get('custom_prompt'):
                combination_prompt = custom_prompt_params.get('custom_prompt')
            
            result = self.combiner.combine_with_background(
                person_image=person_image,
                background_image=background_image,
                combination_prompt=combination_prompt
            )
            
            style_info = f" with {prompt_style} style" if prompt_style != "Custom" else ""
            return result, f"✅ New image generated successfully using Gemini 2.5 Flash Image AI{style_info}!"
            
        except Exception as e:
            return None, f"❌ Error: {str(e)}"
    
    def create_interface(self):
        """Create and return the Gradio interface."""
        
        app = self
        
        # Custom CSS for better styling
        css = """
        .gradio-container {
            font-family: 'Arial', sans-serif;
        }
        .tab-nav button {
            font-size: 16px;
            font-weight: bold;
        }
        .image-container {
            border: 2px dashed #ccc;
            border-radius: 10px;
        }
        """
        
        with gr.Blocks(css=css, title="🎨 AI Image Combiner", theme=gr.themes.Soft()) as interface:
            
            # Header
            gr.Markdown(
                """
                # 🎨 AI Image Combiner
                
                **Generate professional photos** by combining person images with backgrounds using **Gemini 2.5 Flash Image**.
                
                **Features:**
                - 🤖 **AI-powered background removal** - Precise person extraction using advanced segmentation
                - 🔮 **Gemini 2.5 Flash Image generation** - Create stunning backgrounds from text prompts
                - 🧠 **True AI image generation** - Gemini creates entirely new images using your person + background as references
                - 🎨 **Natural composition** - Generated images have realistic lighting, shadows, perspective & color matching
                - 🖼️ **Custom background** image support
                
                **Note:** The AI doesn't just paste images together - it generates a brand new photograph where the person 
                appears naturally in the background environment with proper lighting and shadows!
                """
            )
            
            # API Key input
            with gr.Row():
                gemini_key_input = gr.Textbox(
                    label="🔑 Gemini API Key",
                    placeholder="Enter your Gemini API key here...",
                    type="password",
                    info="Required for AI background generation and enhanced image combination"
                )
            
            # Main interface with tabs
            with gr.Tabs():
                
                # Tab 1: Generate Background with Prompt
                with gr.TabItem("🤖 Generate Background"):
                    with gr.Row():
                        with gr.Column(scale=1):
                            gr.Markdown("### 📷 Upload Person Image")
                            person_img_prompt = gr.Image(
                                label="Person Image",
                                type="pil",
                                sources=["upload", "webcam"],
                                interactive=True
                            )
                            
                            gr.Markdown("### 📝 Background Description")
                            background_prompt = gr.Textbox(
                                label="Background Prompt",
                                placeholder="Describe the background you want (e.g., 'sunset beach', 'modern office', 'forest path')...",
                                lines=3,
                                info="Be descriptive for better results",
                                value="A high-resolution black and white photograph of a minimalist modern room, captured with soft natural light, showcasing clean lines, monochrome textures, and realistic shadows. Shot with a 35mm lens at f/8, ISO 200, and daylight white balance."
                            )
                            
                            # AI Combination Settings
                            with gr.Accordion("🎨 Style Settings", open=True):
                                prompt_style_1 = gr.Dropdown(
                                    label="Prompt Style Template",
                                    choices=["Product Photography", "Photorealistic Portrait", "Composite Scene", "Custom"],
                                    value="Composite Scene",
                                    info="Select a pre-configured prompt style or use custom"
                                )
                                
                                # Parameters for Product Photography
                                with gr.Group(visible=False) as product_params_1:
                                    gr.Markdown("**Product Photography Parameters**")
                                    prod_desc_1 = gr.Textbox(label="Product Description", value="the subject", placeholder="e.g., modern smartphone")
                                    bg_surface_1 = gr.Textbox(label="Background Surface", value="a clean white surface", placeholder="e.g., marble countertop")
                                    lighting_setup_1 = gr.Textbox(label="Lighting Setup", value="three-point softbox setup", placeholder="e.g., ring light with diffuser")
                                    lighting_purpose_1 = gr.Textbox(label="Lighting Purpose", value="eliminate shadows and highlight details")
                                    camera_angle_1 = gr.Textbox(label="Camera Angle", value="slightly elevated angle", placeholder="e.g., 45-degree angle")
                                    feature_1 = gr.Textbox(label="Feature to Showcase", value="the product features")
                                    key_detail_1 = gr.Textbox(label="Focus Detail", value="the product")
                                    aspect_ratio_1 = gr.Textbox(label="Aspect Ratio", value="4:3 aspect ratio")
                                
                                # Parameters for Photorealistic Portrait
                                with gr.Group(visible=False) as portrait_params_1:
                                    gr.Markdown("**Photorealistic Portrait Parameters**")
                                    shot_type_1 = gr.Textbox(label="Shot Type", value="medium shot", placeholder="e.g., close-up, full body")
                                    subject_1 = gr.Textbox(label="Subject", value="a person")
                                    action_1 = gr.Textbox(label="Action/Expression", value="looking at camera with a natural expression")
                                    environment_1 = gr.Textbox(label="Environment", value="a modern indoor setting")
                                    lighting_desc_1 = gr.Textbox(label="Lighting Description", value="natural window light from the side")
                                    mood_1 = gr.Textbox(label="Mood", value="professional and welcoming")
                                    camera_lens_1 = gr.Textbox(label="Camera/Lens Details", value="full-frame camera with 50mm f/1.8 lens")
                                    textures_1 = gr.Textbox(label="Key Textures", value="skin tones, clothing fabric, and background details")
                                    aspect_ratio_port_1 = gr.Textbox(label="Aspect Ratio", value="16:9")
                                
                                # Parameters for Composite Scene
                                with gr.Group(visible=True) as composite_params_1:
                                    gr.Markdown("**Composite Scene Parameters**")
                                    element1_1 = gr.Textbox(label="Element from Person Image", value="the subject from the first image, seamless, professional composition with realistic lighting and shadows")
                                    element2_1 = gr.Textbox(label="Element from Background", value="the background from the second image")
                                    final_scene_1 = gr.Textbox(label="Final Scene Description", value="seamless, professional composition with realistic lighting and shadows")
                                
                                # Custom prompt
                                with gr.Group(visible=False) as custom_params_1:
                                    gr.Markdown("**Custom Prompt**")
                                    custom_prompt_1 = gr.Textbox(
                                        label="Custom Combination Prompt",
                                        placeholder="Enter your custom prompt here...",
                                        lines=3
                                    )
                                
                                # Update visibility based on selection
                                def update_params_visibility_1(style):
                                    return (
                                        gr.update(visible=(style == "Product Photography")),
                                        gr.update(visible=(style == "Photorealistic Portrait")),
                                        gr.update(visible=(style == "Composite Scene")),
                                        gr.update(visible=(style == "Custom"))
                                    )
                                
                                prompt_style_1.change(
                                    fn=update_params_visibility_1,
                                    inputs=[prompt_style_1],
                                    outputs=[product_params_1, portrait_params_1, composite_params_1, custom_params_1]
                                )
                            
                            generate_btn = gr.Button("🎨 Generate Combined Image", variant="primary", size="lg")
                        
                        with gr.Column(scale=1):
                            gr.Markdown("### 🖼️ Result")
                            output_img_prompt = gr.Image(
                                label="Combined Image",
                                type="pil",
                                interactive=False
                            )
                            status_prompt = gr.Textbox(
                                label="Status",
                                interactive=False,
                                placeholder="Status will appear here..."
                            )
                
                # Tab 2: Use Custom Background
                with gr.TabItem("🖼️ Custom Background"):
                    with gr.Row():
                        with gr.Column(scale=1):
                            gr.Markdown("### 📷 Upload Images")
                            person_img_bg = gr.Image(
                                label="Person Image",
                                type="pil",
                                sources=["upload", "webcam"],
                                interactive=True
                            )
                            background_img = gr.Image(
                                label="Background Image",
                                type="pil",
                                sources=["upload"],
                                interactive=True
                            )
                            
                            # AI Combination Settings
                            with gr.Accordion("🎨 Style Settings", open=True):
                                prompt_style_2 = gr.Dropdown(
                                    label="Prompt Style Template",
                                    choices=["Product Photography", "Photorealistic Portrait", "Composite Scene", "Custom"],
                                    value="Composite Scene",
                                    info="Select a pre-configured prompt style or use custom"
                                )
                                
                                # Parameters for Product Photography
                                with gr.Group(visible=False) as product_params_2:
                                    gr.Markdown("**Product Photography Parameters**")
                                    prod_desc_2 = gr.Textbox(label="Product Description", value="the subject", placeholder="e.g., modern smartphone")
                                    bg_surface_2 = gr.Textbox(label="Background Surface", value="a clean white surface", placeholder="e.g., marble countertop")
                                    lighting_setup_2 = gr.Textbox(label="Lighting Setup", value="three-point softbox setup", placeholder="e.g., ring light with diffuser")
                                    lighting_purpose_2 = gr.Textbox(label="Lighting Purpose", value="eliminate shadows and highlight details")
                                    camera_angle_2 = gr.Textbox(label="Camera Angle", value="slightly elevated angle", placeholder="e.g., 45-degree angle")
                                    feature_2 = gr.Textbox(label="Feature to Showcase", value="the product features")
                                    key_detail_2 = gr.Textbox(label="Focus Detail", value="the product")
                                    aspect_ratio_2 = gr.Textbox(label="Aspect Ratio", value="4:3 aspect ratio")
                                
                                # Parameters for Photorealistic Portrait
                                with gr.Group(visible=False) as portrait_params_2:
                                    gr.Markdown("**Photorealistic Portrait Parameters**")
                                    shot_type_2 = gr.Textbox(label="Shot Type", value="medium shot", placeholder="e.g., close-up, full body")
                                    subject_2 = gr.Textbox(label="Subject", value="a person")
                                    action_2 = gr.Textbox(label="Action/Expression", value="looking at camera with a natural expression")
                                    environment_2 = gr.Textbox(label="Environment", value="a modern indoor setting")
                                    lighting_desc_2 = gr.Textbox(label="Lighting Description", value="natural window light from the side")
                                    mood_2 = gr.Textbox(label="Mood", value="professional and welcoming")
                                    camera_lens_2 = gr.Textbox(label="Camera/Lens Details", value="full-frame camera with 50mm f/1.8 lens")
                                    textures_2 = gr.Textbox(label="Key Textures", value="skin tones, clothing fabric, and background details")
                                    aspect_ratio_port_2 = gr.Textbox(label="Aspect Ratio", value="16:9")
                                
                                # Parameters for Composite Scene
                                with gr.Group(visible=True) as composite_params_2:
                                    gr.Markdown("**Composite Scene Parameters**")
                                    element1_2 = gr.Textbox(label="Element from Person Image", value="the subject from the first image")
                                    element2_2 = gr.Textbox(label="Element from Background", value="the background from the second image")
                                    final_scene_2 = gr.Textbox(label="Final Scene Description", value="seamless, professional composition with realistic lighting and shadows")
                                
                                # Custom prompt
                                with gr.Group(visible=False) as custom_params_2:
                                    gr.Markdown("**Custom Prompt**")
                                    custom_prompt_2 = gr.Textbox(
                                        label="Custom Combination Prompt",
                                        placeholder="Enter your custom prompt here...",
                                        lines=3
                                    )
                                
                                # Update visibility based on selection
                                def update_params_visibility_2(style):
                                    return (
                                        gr.update(visible=(style == "Product Photography")),
                                        gr.update(visible=(style == "Photorealistic Portrait")),
                                        gr.update(visible=(style == "Composite Scene")),
                                        gr.update(visible=(style == "Custom"))
                                    )
                                
                                prompt_style_2.change(
                                    fn=update_params_visibility_2,
                                    inputs=[prompt_style_2],
                                    outputs=[product_params_2, portrait_params_2, composite_params_2, custom_params_2]
                                )
                            
                            # Advanced settings (for algorithmic fallback)
                            with gr.Accordion("⚙️ Advanced Settings (Algorithmic Mode)", open=False):
                                scale_2 = gr.Slider(
                                    minimum=0.1, maximum=2.0, value=1.0, step=0.1,
                                    label="Person Scale"
                                )
                                # Update visibility based on selection
                                def update_params_visibility_2(style):
                                    return (
                                        gr.update(visible=(style == "Product Photography")),
                                        gr.update(visible=(style == "Photorealistic Portrait")),
                                        gr.update(visible=(style == "Composite Scene")),
                                        gr.update(visible=(style == "Custom"))
                                    )
                                
                                prompt_style_2.change(
                                    fn=update_params_visibility_2,
                                    inputs=[prompt_style_2],
                                    outputs=[product_params_2, portrait_params_2, composite_params_2, custom_params_2]
                                )
                            
                            combine_btn = gr.Button("🎨 Combine Images", variant="primary", size="lg")
                        
                        with gr.Column(scale=1):
                            gr.Markdown("### 🖼️ Result")
                            output_img_bg = gr.Image(
                                label="Combined Image",
                                type="pil",
                                interactive=False
                            )
                            status_bg = gr.Textbox(
                                label="Status",
                                interactive=False,
                                placeholder="Status will appear here..."
                            )
            
            # Example gallery
            with gr.Accordion("📸 Example Results", open=False):
                gr.Markdown("Here you can see example results of the image combination process.")
                # You can add example images here
            
            # Instructions
            with gr.Accordion("📖 Instructions", open=False):
                gr.Markdown(
                    """
                    ## How to Use:
                    
                    1. **Enter your Gemini API Key** at the top of the page
                    2. **Choose your method**:
                       - **Generate Background**: Upload person image + text prompt for AI background generation
                       - **Custom Background**: Upload person image + background image
                    3. **Choose a prompt style** and customize parameters
                    4. **Click the button** to generate your image
                    5. **Download** your result!
                    
                    ## How Gemini AI Generation Works:
                    
                    Unlike simple image overlay tools, this app uses **Gemini 2.5 Flash Image** to:
                    - 🎨 **Generate a completely new photograph** (not just paste images)
                    - 💡 **Match lighting** between person and background realistically
                    - 🌗 **Create natural shadows** that match the environment
                    - 🎨 **Adjust color temperature** to match the scene
                    - 📐 **Fix perspective** so the person appears naturally in the space
                    - ✨ **Blend everything seamlessly** as if shot in one take
                    
                    ## Tips for Best Results:
                    - **High-quality images** with clear person subjects work best
                    - **Good lighting** in person images improves AI processing
                    - **Be specific** with prompt style parameters
                    - **Descriptive background prompts** help Gemini generate better backgrounds
                    - **Composite Scene style** works great for natural image generation
                    """
                )
            
            # Event handlers
            
            # Helper function to gather parameters for tab 1
            def gather_params_1(prompt_style, prod_desc, bg_surface, lighting_setup, lighting_purpose,
                              camera_angle, feature, key_detail, aspect_ratio,
                              shot_type, subject, action, environment, lighting_desc, mood, camera_lens, textures, aspect_ratio_port,
                              element1, element2, final_scene, custom_prompt):
                params = {
                    'product_description': prod_desc,
                    'background_surface': bg_surface,
                    'lighting_setup': lighting_setup,
                    'lighting_purpose': lighting_purpose,
                    'camera_angle': camera_angle,
                    'feature': feature,
                    'key_detail': key_detail,
                    'aspect_ratio': aspect_ratio,
                    'shot_type': shot_type,
                    'subject': subject,
                    'action': action,
                    'environment': environment,
                    'lighting_description': lighting_desc,
                    'mood': mood,
                    'camera_lens': camera_lens,
                    'textures': textures,
                    'element1': element1,
                    'element2': element2,
                    'final_scene': final_scene,
                    'custom_prompt': custom_prompt
                }
                return params
            
            # Helper function to gather parameters for tab 2
            def gather_params_2(prompt_style, prod_desc, bg_surface, lighting_setup, lighting_purpose,
                              camera_angle, feature, key_detail, aspect_ratio,
                              shot_type, subject, action, environment, lighting_desc, mood, camera_lens, textures, aspect_ratio_port,
                              element1, element2, final_scene, custom_prompt):
                params = {
                    'product_description': prod_desc,
                    'background_surface': bg_surface,
                    'lighting_setup': lighting_setup,
                    'lighting_purpose': lighting_purpose,
                    'camera_angle': camera_angle,
                    'feature': feature,
                    'key_detail': key_detail,
                    'aspect_ratio': aspect_ratio,
                    'shot_type': shot_type,
                    'subject': subject,
                    'action': action,
                    'environment': environment,
                    'lighting_description': lighting_desc,
                    'mood': mood,
                    'camera_lens': camera_lens,
                    'textures': textures,
                    'element1': element1,
                    'element2': element2,
                    'final_scene': final_scene,
                    'custom_prompt': custom_prompt
                }
                return params
            
            # Wrapper for tab 1
            def process_tab1(person_img, bg_prompt, prompt_style,
                           prod_desc, bg_surface, lighting_setup, lighting_purpose, camera_angle, feature, key_detail, aspect_ratio,
                           shot_type, subject, action, environment, lighting_desc, mood, camera_lens, textures, aspect_ratio_port,
                           element1, element2, final_scene, custom_prompt, gemini_key):
                print(f"DEBUG Tab1 - Received prompt_style type: {type(prompt_style)}, value: {prompt_style}")
                params = gather_params_1(prompt_style, prod_desc, bg_surface, lighting_setup, lighting_purpose,
                                       camera_angle, feature, key_detail, aspect_ratio,
                                       shot_type, subject, action, environment, lighting_desc, mood, camera_lens, textures, aspect_ratio_port,
                                       element1, element2, final_scene, custom_prompt)
                return app.combine_with_prompt(person_img, bg_prompt, prompt_style, params, gemini_key)
            
            # Wrapper for tab 2
            def process_tab2(person_img, bg_img, prompt_style,
                           prod_desc, bg_surface, lighting_setup, lighting_purpose, camera_angle, feature, key_detail, aspect_ratio,
                           shot_type, subject, action, environment, lighting_desc, mood, camera_lens, textures, aspect_ratio_port,
                           element1, element2, final_scene, custom_prompt, gemini_key):
                print(f"DEBUG Tab2 - Received prompt_style type: {type(prompt_style)}, value: {prompt_style}")
                params = gather_params_2(prompt_style, prod_desc, bg_surface, lighting_setup, lighting_purpose,
                                       camera_angle, feature, key_detail, aspect_ratio,
                                       shot_type, subject, action, environment, lighting_desc, mood, camera_lens, textures, aspect_ratio_port,
                                       element1, element2, final_scene, custom_prompt)
                return app.combine_with_background(person_img, bg_img, prompt_style, params, gemini_key)
            
            generate_btn.click(
                fn=process_tab1,
                inputs=[
                    person_img_prompt,
                    background_prompt,
                    prompt_style_1,
                    prod_desc_1, bg_surface_1, lighting_setup_1, lighting_purpose_1, camera_angle_1, feature_1, key_detail_1, aspect_ratio_1,
                    shot_type_1, subject_1, action_1, environment_1, lighting_desc_1, mood_1, camera_lens_1, textures_1, aspect_ratio_port_1,
                    element1_1, element2_1, final_scene_1,
                    custom_prompt_1,
                    gemini_key_input
                ],
                outputs=[output_img_prompt, status_prompt]
            )
            
            combine_btn.click(
                fn=process_tab2,
                inputs=[
                    person_img_bg,
                    background_img,
                    prompt_style_2,
                    prod_desc_2, bg_surface_2, lighting_setup_2, lighting_purpose_2, camera_angle_2, feature_2, key_detail_2, aspect_ratio_2,
                    shot_type_2, subject_2, action_2, environment_2, lighting_desc_2, mood_2, camera_lens_2, textures_2, aspect_ratio_port_2,
                    element1_2, element2_2, final_scene_2,
                    custom_prompt_2,
                    gemini_key_input
                ],
                outputs=[output_img_bg, status_bg]
            )
        
        return interface


def main():
    """Main function to launch the Gradio app."""
    app = ImageCombinerApp()
    interface = app.create_interface()
    
    # Launch the app
    interface.launch(
        server_name="0.0.0.0",  # Allow external access
        server_port=7860,       # Default Gradio port
        share=True,             # Create a public link
        debug=False              # Enable debug mode
    )


if __name__ == "__main__":
    main()