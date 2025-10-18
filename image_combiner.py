"""
Image Combiner Class for combining person images with generated backgrounds using Gemini AI.
"""

import io
import re
import base64
import requests
from PIL import Image, ImageFilter, ImageEnhance
from typing import Optional, Tuple
import google.generativeai as genai
from rembg import remove, new_session

# Try to import the new genai client
try:
    from google import genai as client_genai
    GENAI_CLIENT_AVAILABLE = True
except ImportError:
    GENAI_CLIENT_AVAILABLE = False
    print("Warning: google-genai client not available. Some features may be limited.")


class ImageCombiner:
    """
    A class to combine person images with generated or provided background images using Gemini AI.
    """
    
    def __init__(self, gemini_api_key: str = None):
        """
        Initialize the ImageCombiner with Gemini API credentials.
        
        Args:
            gemini_api_key (str): Your Gemini API key
        """
        self.gemini_api_key = gemini_api_key
        
        if gemini_api_key:
            genai.configure(api_key=gemini_api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
            # Initialize Gemini client for image generation
            if GENAI_CLIENT_AVAILABLE:
                self.client = client_genai.Client(api_key=gemini_api_key)
            else:
                self.client = None
        else:
            self.client = None
        
        # Initialize background removal session
        self.bg_removal_session = new_session('u2net')
        
    def remove_background(self, image: Image.Image) -> Image.Image:
        """
        Remove background from an image using rembg.
        
        Args:
            image (PIL.Image): Input image with person
            
        Returns:
            PIL.Image: Image with background removed (transparent background)
        """
        # Convert PIL image to bytes
        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format='PNG')
        img_byte_arr = img_byte_arr.getvalue()
        
        # Remove background
        output = remove(img_byte_arr, session=self.bg_removal_session)
        
        # Convert back to PIL Image
        result_image = Image.open(io.BytesIO(output)).convert("RGBA")
        return result_image
    
    def generate_background_with_gemini(self, prompt: str, width: int = 1024, height: int = 1024) -> Image.Image:
        """
        Generate a background image using Gemini 2.5 Flash Image model.
        
        Args:
            prompt (str): Description of the desired background
            width (int): Width of the generated image
            height (int): Height of the generated image
            
        Returns:
            PIL.Image: Generated background image
        """
        try:
            if not self.gemini_api_key or not self.client:
                raise Exception("Gemini API key not configured or client not available. Please check your API key.")
            
            # Use Gemini 2.5 Flash Image model to generate background
            full_prompt = (
                f"Create a high-quality background image: {prompt}. "
                f"The image should be {width}x{height} pixels, suitable as a background for portrait photography. "
                f"Make it visually appealing and professional looking with good lighting."
            )
            
            print(f"Generating background with Gemini 2.5 Flash Image: '{prompt}'")
            response = self.client.models.generate_content(
                model="gemini-2.5-flash-image",
                contents=[full_prompt],
            )
            
            # Check if response has valid candidates and content
            if not response or not response.candidates or len(response.candidates) == 0:
                raise Exception("No response from Gemini API. Please verify your API key is valid and has the correct permissions.")
            
            if not response.candidates[0] or not response.candidates[0].content:
                raise Exception("Empty response from Gemini API. Your API key might be invalid, expired, or lack image generation permissions.")
            
            # Extract image from response
            if hasattr(response.candidates[0].content, 'parts'):
                for part in response.candidates[0].content.parts:
                    if hasattr(part, 'inline_data') and part.inline_data is not None:
                        image = Image.open(io.BytesIO(part.inline_data.data))
                        # Resize to requested dimensions
                        image = image.resize((width, height), Image.Resampling.LANCZOS)
                        return image
            
            # If no image generated, raise error
            raise Exception("No image data returned from Gemini. Please check your API key and ensure it has image generation access.")
            
        except AttributeError as e:
            raise Exception(f"API response format error. Your Gemini API key might be invalid or expired. Please verify your API key. Error: {str(e)}")
        except TypeError as e:
            raise Exception(f"Invalid API response. Your Gemini API key may have insufficient permissions. Please check your API key. Error: {str(e)}")
        except Exception as e:
            error_msg = str(e)
            if "API key" not in error_msg:
                error_msg = f"{error_msg}. If this persists, please verify your Gemini API key."
            raise Exception(error_msg)
    
    def combine_images_with_gemini(self, person_no_bg: Image.Image, background: Image.Image, prompt: str = None) -> Image.Image:
        """
        Use Gemini 2.5 Flash Image to generate a new image combining person and background.

        Args:
            person_no_bg (PIL.Image): Person image with background removed
            background (PIL.Image): Background image
            prompt (str, optional): Additional prompt for generation style

        Returns:
            PIL.Image: AI-generated combined image
        """
        if not self.gemini_api_key or not self.client:
            raise Exception("Gemini API key not configured or client not available")

        # Create generation prompt
        if prompt:
            text_input = (
                f"Create a professional photograph. Take the person from the first image "
                f"and place them in the environment from the second image. Generate a realistic shot "
                f"with the lighting and shadows adjusted to match the background environment. {prompt}"
            )
        else:
            text_input = (
                "Create a professional photograph. Take the person from the first image "
                "and place them in the environment from the second image. Generate a realistic, "
                "natural-looking shot with the lighting and shadows adjusted to match the background environment. "
                "The person should look like they were actually photographed in this location."
            )

        # Resize person image to limit payload size
        max_dim = 1600
        pw, ph = person_no_bg.size
        if max(pw, ph) > max_dim:
            scale = max_dim / max(pw, ph)
            new_size = (int(pw * scale), int(ph * scale))
            person_no_bg = person_no_bg.resize(new_size, Image.Resampling.LANCZOS)

        # Call Gemini
        response = self.client.models.generate_content(
            model="gemini-2.5-flash-image",
            contents=[person_no_bg, background, text_input],
        )

        # Extract image parts
        try:
            if not response or not response.candidates:
                raise Exception("No response received from Gemini API. Please check your API key and try again.")
            
            if not response.candidates[0]:
                raise Exception("Empty response from Gemini API. Your API key might be invalid or expired.")
            
            if not response.candidates[0].content:
                raise Exception("No content in response. Please verify your Gemini API key is valid and has the correct permissions.")
            
            if not response.candidates[0].content.parts:
                raise Exception("No image data in response. Your API key may not have access to the image generation feature.")
            
            image_parts = [
                part.inline_data.data
                for part in response.candidates[0].content.parts
                if hasattr(part, 'inline_data') and part.inline_data
            ]

            if image_parts:
                return Image.open(io.BytesIO(image_parts[0]))

            raise Exception("No image generated from Gemini. Please check your API key and ensure it has image generation permissions.")
        except AttributeError as e:
            raise Exception(f"API response format error. Your Gemini API key might be invalid or expired. Please verify your API key. Error: {str(e)}")
        except TypeError as e:
            raise Exception(f"Invalid API response. Your Gemini API key may have insufficient permissions or be incorrectly configured. Error: {str(e)}")
    
    def combine_images(self, person_image: Image.Image, background: Optional[Image.Image] = None,
                      background_prompt: Optional[str] = None, combination_prompt: str = None) -> Image.Image:
        """
        Main method to combine person image with background using Gemini AI.

        Args:
            person_image (PIL.Image): Image containing a person
            background (PIL.Image, optional): Background image to use
            background_prompt (str, optional): Prompt to generate background if no background image provided
            combination_prompt (str, optional): Additional prompt for AI combination style

        Returns:
            PIL.Image: Combined image
        """
        # Remove background from person image
        print("Removing background from person image...")
        person_no_bg = self.remove_background(person_image)

        # Generate or use provided background
        if background is None:
            if background_prompt:
                print(f"Generating background with prompt: '{background_prompt}'")
                if self.gemini_api_key:
                    background = self.generate_background_with_gemini(background_prompt, width=1024, height=1024)
                else:
                    raise ValueError("Gemini API key not configured. Cannot generate background.")
            else:
                raise ValueError("Either background image or background_prompt must be provided")

        # Use Gemini AI for combination
        if not self.gemini_api_key:
            raise ValueError("❌ Gemini API key not configured. Please enter a valid API key.")
        
        if not self.client:
            raise ValueError("❌ Gemini client not available. Please check your API key and ensure google-genai is installed correctly.")
        
        try:
            print("Using Gemini AI to combine images...")
            return self.combine_images_with_gemini(person_no_bg, background, combination_prompt)
        except AttributeError as e:
            raise Exception(f"❌ API Key Error: Your Gemini API key appears to be invalid or expired. Please verify your API key and try again. Details: {str(e)}")
        except TypeError as e:
            raise Exception(f"❌ API Key Error: Invalid response from Gemini API. Your API key may lack the necessary permissions for image generation. Please check your API key. Details: {str(e)}")
        except Exception as e:
            error_msg = str(e)
            if "API key" in error_msg.lower() or "permission" in error_msg.lower():
                raise Exception(f"❌ {error_msg}")
            else:
                raise Exception(f"❌ Gemini AI generation failed: {error_msg}. Please verify your API key is valid and has image generation permissions.")
    
    def combine_with_prompt(self, person_image: Image.Image, background_prompt: str,
                           combination_prompt: str = None) -> Image.Image:
        """
        Convenience method to combine person image with AI-generated background.
        
        Args:
            person_image (PIL.Image): Image containing a person
            background_prompt (str): Prompt for background generation
            combination_prompt (str, optional): Additional prompt for AI combination style
            
        Returns:
            PIL.Image: Combined image
        """
        return self.combine_images(person_image, background_prompt=background_prompt, 
                                 combination_prompt=combination_prompt)
    
    def combine_with_background(self, person_image: Image.Image, background_image: Image.Image,
                               combination_prompt: str = None) -> Image.Image:
        """
        Convenience method to combine person image with provided background.
        
        Args:
            person_image (PIL.Image): Image containing a person
            background_image (PIL.Image): Background image to use
            combination_prompt (str, optional): Additional prompt for AI combination style
            
        Returns:
            PIL.Image: Combined image
        """
        return self.combine_images(person_image, background=background_image,
                                 combination_prompt=combination_prompt)