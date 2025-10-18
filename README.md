# 🎨 AI Image Combiner with Nano Banana

An advanced image processing application that combines person images with backgrounds using **Nano Banana AI** for professional, natural-looking results with intelligent lighting, shadows, and perspective matching.

## ✨ Features

- 🍌 **Nano Banana AI Combination**: Professional-grade AI-powered image combination with realistic lighting and shadows
- 🤖 **AI-Powered Background Removal**: Automatically extract persons from images using state-of-the-art segmentation
- 🎭 **AI Background Generation**: Generate custom backgrounds using text prompts  
- 🖼️ **Custom Background Support**: Use your own background images
- ⚙️ **Algorithmic Fallback**: Traditional image processing as backup
- 🌐 **Web Interface**: User-friendly Gradio interface accessible from any browser
- 📱 **Responsive Design**: Works on desktop and mobile devices

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- **Nano Banana API key** (required for AI combination)
- Google Gemini API key (optional, for background generation) - ([Get one here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone or download the repository:**
   ```bash
   git clone <your-repo-url>
   cd image_combiner
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to `http://localhost:7860`

## 🛠️ Usage

### Method 1: Generate Background with AI

1. **Enter your API keys**:
   - **Nano Banana API key** (required for AI combination)
   - **Gemini API key** (optional, for background generation)
2. **Upload a person image** (JPG, PNG, or WebP)
3. **Describe your desired background** (e.g., "sunset beach", "modern office", "enchanted forest")
4. **Choose combination mode**: AI-powered (recommended) or Algorithmic
5. **Add combination style** (optional): e.g., "cinematic lighting", "professional studio setup"
6. **Click "Generate Combined Image"**

### Method 2: Use Custom Background

1. **Enter your API keys** (at least Nano Banana for AI combination)
2. **Upload a person image** and **background image**
3. **Choose combination mode**: AI-powered (recommended) or Algorithmic  
4. **Add combination style** (optional): Describe how images should be combined
5. **Click "Combine Images"**

### Advanced Settings

- **Person Scale**: Resize the person relative to the background (0.1x to 2.0x)
- **Brightness**: Adjust person brightness to match background lighting (0.5x to 2.0x)
- **Contrast**: Modify person contrast for better integration (0.5x to 2.0x)
- **Edge Feathering**: Soften edges for seamless blending (0 to 10 pixels)

## 📁 Project Structure

```
image_combiner/
├── app.py                 # Gradio web interface
├── image_combiner.py      # Main ImageCombiner class
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── examples/             # Example images (optional)
```

## 🧩 Core Components

### ImageCombiner Class

The main class provides the following methods:

- `remove_background()`: Remove background using AI-powered segmentation
- `generate_background()`: Create backgrounds from text prompts
- `combine_images()`: Main combination method with advanced options
- `combine_with_prompt()`: Convenience method for AI-generated backgrounds
- `combine_with_background()`: Convenience method for custom backgrounds

### Key Features

- **Background Removal**: Uses U²-Net model for precise person segmentation
- **Edge Blending**: Gaussian blur on alpha channels for natural transitions
- **Lighting Adjustment**: Automatic brightness and contrast matching
- **Smart Positioning**: Automatic centering with manual override options

## 🔧 Configuration

### Environment Variables (Optional)

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

### API Keys

You need a Google Gemini API key:

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Enter it in the web interface or save it as an environment variable

## 📸 Examples

### Input Requirements

**Person Images:**
- Clear subject with good lighting
- Minimal background clutter
- High resolution recommended (1024x1024 or higher)

**Background Prompts:**
- Be specific: "Golden sunset over calm ocean waves"
- Include style: "Professional studio backdrop with soft lighting"
- Add mood: "Mystical forest with rays of sunlight filtering through trees"

## 🎯 Tips for Best Results

1. **Use high-quality images** with good resolution and lighting
2. **Ensure clear subject separation** from background in person images
3. **Be descriptive** with background prompts for better AI generation
4. **Experiment with settings** to match lighting and atmosphere
5. **Use consistent lighting direction** between person and background

## 🐛 Troubleshooting

### Common Issues

**Import Errors:**
```bash
pip install --upgrade -r requirements.txt
```

**API Key Issues:**
- Ensure your Gemini API key is valid and has sufficient quota
- Check that the key is entered correctly (no extra spaces)

**Memory Issues:**
- Use smaller images (resize to 1024x1024 max)
- Close other applications to free up RAM

**Slow Processing:**
- Background removal can take 10-30 seconds for large images
- Consider using a GPU for faster processing

### Performance Optimization

- **GPU Support**: Install `torch` with CUDA support for faster background removal
- **Image Size**: Resize large images to 1024x1024 for optimal performance
- **Batch Processing**: Process multiple images by running the script multiple times

## 🔄 Updates and Maintenance

### Updating Dependencies

```bash
pip install --upgrade -r requirements.txt
```

### Adding New Features

The modular design makes it easy to extend:

- Add new background generation services
- Implement additional blending modes
- Create custom image filters
- Add batch processing capabilities

## 📄 License

This project is provided as-is for educational and personal use. Please ensure compliance with Google's Gemini AI usage policies and respect image copyrights.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for:

- Bug fixes
- Performance improvements  
- New features
- Documentation updates

## 📞 Support

If you encounter issues:

1. Check the troubleshooting section above
2. Ensure all dependencies are properly installed
3. Verify your API key is valid
4. Check that your images meet the recommended specifications

---

**Made with ❤️ using Python, Gradio, and Google Gemini AI**