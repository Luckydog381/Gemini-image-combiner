"""
Enhanced Image Combiner with additional utility functions
"""

import os
from dotenv import load_dotenv
from image_combiner import ImageCombiner
from PIL import Image

# Load environment variables
load_dotenv()


def create_combiner_from_env() -> ImageCombiner:
    """
    Create an ImageCombiner instance using environment variables.
    
    Returns:
        ImageCombiner: Configured combiner instance
        
    Raises:
        ValueError: If neither API key is found in environment
    """
    gemini_api_key = os.getenv('GEMINI_API_KEY')
    nano_banana_api_key = os.getenv('NANO_BANANA_API_KEY')
    
    if not gemini_api_key and not nano_banana_api_key:
        raise ValueError(
            "No API keys found in environment variables. "
            "Please set NANO_BANANA_API_KEY and/or GEMINI_API_KEY in your .env file."
        )
    
    return ImageCombiner(gemini_api_key, nano_banana_api_key)


def batch_process_images(image_folder: str, output_folder: str, 
                        background_prompt: str, **kwargs):
    """
    Process multiple images in a folder with the same background prompt.
    
    Args:
        image_folder (str): Path to folder containing person images
        output_folder (str): Path to save combined images
        background_prompt (str): Background description for all images
        **kwargs: Additional parameters for combine_images method
    """
    combiner = create_combiner_from_env()
    
    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)
    
    # Process all images in the folder
    for filename in os.listdir(image_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
            input_path = os.path.join(image_folder, filename)
            output_path = os.path.join(output_folder, f"combined_{filename}")
            
            try:
                # Load image
                person_image = Image.open(input_path)
                
                # Combine with background
                result = combiner.combine_with_prompt(
                    person_image=person_image,
                    background_prompt=background_prompt,
                    **kwargs
                )
                
                # Save result
                result.save(output_path)
                print(f"✅ Processed: {filename} -> combined_{filename}")
                
            except Exception as e:
                print(f"❌ Error processing {filename}: {e}")


def create_examples():
    """
    Create example images for demonstration purposes.
    """
    examples_folder = "examples"
    os.makedirs(examples_folder, exist_ok=True)
    
    print("To create examples, add some person images to the 'examples' folder")
    print("Then run batch_process_images() with different prompts")


if __name__ == "__main__":
    # Example usage
    print("Image Combiner Utilities")
    print("Available functions:")
    print("- create_combiner_from_env(): Create combiner from .env file")
    print("- batch_process_images(): Process multiple images")
    print("- create_examples(): Set up examples folder")