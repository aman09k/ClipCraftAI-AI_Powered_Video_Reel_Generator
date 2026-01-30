# ClipCraftAI - AI-Powered Video Reel Generator

Transform your images and text descriptions into engaging video reels with ClipCraftAI. This Flask web application automates the process of creating videos from image sequences and generates synchronized audio narration.

## Features

- 📸 **Image Upload**: Upload multiple images in sequence to create your reel
- ✍️ **Text Description**: Add custom descriptions for your videos
- 🎬 **Auto Video Generation**: Automatic conversion from images to video using FFmpeg
- 🔊 **Text-to-Speech**: Generate audio narration from text descriptions
- 🎨 **Gallery View**: Browse and view all your generated reels
- 🆔 **UUID Organization**: Unique ID for each project ensuring organized storage

## Tech Stack

- **Backend**: Flask, Python
- **Video Processing**: FFmpeg
- **Frontend**: HTML, CSS, JavaScript
- **Audio Processing**: Text-to-Speech conversion
- **Web Server**: Flask development server

## Requirements

- Python 3.7+
- Flask
- FFmpeg (must be installed separately)
- pyttsx3 (for text-to-speech)

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/ClipCraftAI.git
   cd ClipCraftAI
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**:
   ```bash
   pip install flask pyttsx3
   ```

4. **Install FFmpeg**:
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) or use `choco install ffmpeg`
   - **Mac**: `brew install ffmpeg`
   - **Linux**: `sudo apt-get install ffmpeg`

## Usage

1. **Start the application**:
   ```bash
   python main.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Create a new reel**:
   - Click on "Create" page
   - Upload multiple images in order
   - Add a description for your reel
   - Submit to generate your video

4. **View your reels**:
   - Navigate to the Gallery page to see all generated reels

## Project Structure

```
ClipCraftAI/
├── main.py                 # Main Flask application
├── config.py               # Configuration settings
├── generate_process.py     # Video generation logic
├── text_to_audio.py        # Text-to-speech conversion
├── templates/              # HTML templates
│   ├── base.html          # Base template
│   ├── index.html         # Home page
│   ├── create.html        # Creation form
│   └── gallery.html       # Gallery view
├── static/                 # Static files
│   ├── css/               # Stylesheets
│   │   ├── style.css
│   │   ├── create.css
│   │   └── gallery.css
│   ├── reels/             # Generated video reels
│   └── songs/             # Generated audio files
├── user_uploads/          # User uploaded images
└── README.md              # This file
```

## Configuration

Edit `config.py` to customize:
- Upload folder paths
- FFmpeg settings
- Video duration per image
- Audio settings
- Flask configuration

## How It Works

1. **Upload Phase**: User uploads multiple images and provides a description
2. **Processing Phase**: 
   - Images are stored in a UUID-named folder
   - FFmpeg combines images with specified duration per frame
   - Text-to-speech generates audio from description
3. **Output Phase**: Generated reel is saved to `static/reels/` and displayed in gallery

## Troubleshooting

- **FFmpeg not found**: Ensure FFmpeg is installed and added to PATH
- **No audio**: Check that pyttsx3 is installed and working
- **Upload size issues**: Adjust max upload size in Flask config if needed
- **Permission errors**: Ensure write permissions for `user_uploads/` and `static/reels/` folders

## Future Enhancements

- [ ] Support for different video formats (MP4, WebM, etc.)
- [ ] Custom transition effects between images
- [ ] Background music selection
- [ ] Video editing interface
- [ ] Cloud storage integration
- [ ] User authentication and project management
- [ ] Advanced audio options (multiple voices, custom pitch/speed)

## Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Happy Reel Creating! 🎥**
