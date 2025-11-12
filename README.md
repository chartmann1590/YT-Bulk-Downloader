# YouTube Bulk Downloader

A Python GUI application for downloading YouTube videos and playlists in bulk. Built with Tkinter and yt-dlp, this tool provides an intuitive interface for batch downloading YouTube content.

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Features

- 🎥 **Download Individual Videos** - Download single YouTube videos with one click
- 📋 **Playlist Support** - Download entire playlists automatically
- 📊 **Queue Management** - Add multiple videos/playlists to a queue
- 📈 **Real-time Progress** - Track download progress with progress bars and speed indicators
- 🎯 **Best Quality** - Automatically selects best available quality (up to 720p)
- 🔊 **Audio Included** - All downloads include audio tracks
- 🛑 **Stop Control** - Cancel downloads at any time
- 💾 **Custom Save Location** - Choose where to save your downloads

## Screenshots

The application features a clean, user-friendly interface with:
- Folder selection dialog
- URL input with queue management
- Real-time progress tracking
- Detailed download logs

## Requirements

- **Python**: 3.7 or higher
- **Internet Connection**: Required for downloading videos
- **Operating System**: Windows, macOS, or Linux

## Installation

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Video-Downloader
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```
   
   Activate it:
   - **Windows**: `venv\Scripts\activate`
   - **macOS/Linux**: `source venv/bin/activate`

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

## Usage

### Basic Workflow

1. **Launch the Application**
   ```bash
   python main.py
   ```

2. **Select Download Folder**
   - Click the "Browse" button
   - Choose a directory where videos will be saved

3. **Add YouTube URLs**
   - Enter a video or playlist URL in the input field
   - Click "Add URL" or press Enter
   - Repeat for multiple videos/playlists

4. **Manage Your Queue**
   - View all queued items in the list
   - Remove individual items or clear the entire queue

5. **Start Downloads**
   - Click "Start Downloads"
   - Monitor progress in real-time
   - Use "Stop" to cancel if needed

### Supported URL Formats

- **Single Video**: `https://www.youtube.com/watch?v=VIDEO_ID`
- **Playlist**: `https://www.youtube.com/playlist?list=PLAYLIST_ID`
- **Short URL**: `https://youtu.be/VIDEO_ID`
- **Playlist Video**: `https://www.youtube.com/watch?v=VIDEO_ID&list=PLAYLIST_ID`

### Download Behavior

- **Quality**: Automatically selects best available quality (up to 720p)
- **Format**: Downloads as MP4 with audio merged
- **Playlists**: Downloads sequentially (one video at a time)
- **Naming**: Files are named using the video title
- **Errors**: Failed downloads are logged but don't stop the queue

## Project Structure

```
Video-Downloader/
├── main.py              # Main application code
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── docs/               # Detailed documentation
│   └── README.md       # Comprehensive guide
├── venv/               # Virtual environment (ignored)
└── .gitignore          # Git ignore rules
```

## Technical Details

### Built With

- **Python 3.7+** - Programming language
- **Tkinter** - GUI framework (included with Python)
- **yt-dlp** - YouTube downloading library
- **threading** - For non-blocking downloads

### Key Features

- Multi-threaded download processing
- Thread-safe GUI updates
- Automatic retry logic
- Progress tracking with speed indicators
- Error handling and logging

## Troubleshooting

### Common Issues

**"Please select a download folder first"**
- Solution: Click "Browse" and select a folder before starting downloads

**"Invalid YouTube URL"**
- Solution: Ensure URL is a valid YouTube video or playlist URL

**Downloads fail immediately**
- Solution: Check internet connection and update yt-dlp: `pip install --upgrade yt-dlp`

**Application appears frozen**
- Solution: Downloads run in background. Check the progress log for status updates

### Getting Help

1. Check the progress log for detailed error messages
2. Verify yt-dlp is up to date: `pip install --upgrade yt-dlp`
3. Test with a simple, known-good YouTube URL
4. See [docs/README.md](docs/README.md) for detailed documentation

## Documentation

For comprehensive documentation including:
- Architecture details
- Advanced usage
- Development guide
- Troubleshooting tips

See the [Documentation](docs/README.md) directory.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source. Check the repository for license details.

## Acknowledgments

- **yt-dlp** - For the excellent YouTube downloading library
- **Python Community** - For the amazing tools and libraries

## Notes

- Downloads are saved in the best available quality
- The application uses yt-dlp, a free and open-source tool
- All downloads include audio tracks
- Playlists are processed sequentially to avoid overwhelming system resources
- Some videos may be region-restricted or unavailable

---

**Enjoy downloading your favorite YouTube content!** 🎉

