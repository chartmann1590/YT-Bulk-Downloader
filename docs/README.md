# YouTube Bulk Downloader - Documentation

## Table of Contents
1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Installation Guide](#installation-guide)
4. [Usage Guide](#usage-guide)
5. [Features](#features)
6. [Technical Details](#technical-details)
7. [Troubleshooting](#troubleshooting)
8. [Development](#development)

## Overview

The YouTube Bulk Downloader is a Python-based GUI application that allows users to download YouTube videos and playlists efficiently. Built with Tkinter for the user interface and yt-dlp for video downloading, it provides a simple and intuitive way to batch download content from YouTube.

### Key Capabilities
- Download individual YouTube videos
- Download entire YouTube playlists
- Queue multiple downloads
- Real-time progress tracking
- Sequential playlist processing (one video at a time)

## Architecture

### Components

1. **Main Application (`main.py`)**
   - `YouTubeDownloader` class: Main application class handling GUI and download logic
   - GUI built with Tkinter and ttk widgets
   - Multi-threaded download processing

2. **Dependencies**
   - `yt-dlp`: Core video downloading library
   - `tkinter`: GUI framework (included with Python)
   - `threading`: For non-blocking downloads

### Class Structure

```
YouTubeDownloader
├── __init__() - Initialize GUI and state
├── setup_gui() - Create and configure UI elements
├── select_folder() - Folder selection dialog
├── add_url() - Add URL to download queue
├── download_video() - Main download handler
├── download_single_video() - Download individual video
├── process_queue() - Process all queued downloads
└── progress_hook() - Update progress during download
```

## Installation Guide

### Prerequisites
- Python 3.7 or higher
- Internet connection
- Windows, macOS, or Linux

### Step-by-Step Installation

1. **Clone or download the repository**
   ```bash
   git clone <repository-url>
   cd Video-Downloader
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```
   - On Windows: `venv\Scripts\activate`
   - On macOS/Linux: `source venv/bin/activate`

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python main.py
   ```

## Usage Guide

### Basic Workflow

1. **Launch the Application**
   ```bash
   python main.py
   ```

2. **Select Download Folder**
   - Click the "Browse" button
   - Choose a directory where videos will be saved
   - The selected path will be displayed

3. **Add URLs to Queue**
   - Enter a YouTube URL in the input field
   - Supported formats:
     - Single video: `https://www.youtube.com/watch?v=VIDEO_ID`
     - Playlist: `https://www.youtube.com/playlist?list=PLAYLIST_ID`
     - Short URL: `https://youtu.be/VIDEO_ID`
   - Click "Add URL" or press Enter
   - Repeat for multiple videos/playlists

4. **Manage Queue**
   - View all queued items in the list
   - Select an item and click "Remove Selected" to remove it
   - Click "Clear Queue" to remove all items

5. **Start Downloads**
   - Click "Start Downloads" button
   - Monitor progress in the progress bar and log area
   - Use "Stop" button to cancel ongoing downloads

### Advanced Usage

#### Download Quality
The application automatically selects the best available quality:
- Prefers progressive formats (not HLS/m3u8)
- Falls back to lower quality if needed
- Maximum resolution: 720p (configurable in code)

#### Playlist Downloads
- Playlists are processed sequentially (one video at a time)
- Progress shows current video number and total count
- Failed videos are logged but don't stop the entire playlist

#### Error Handling
- Invalid URLs are rejected before adding to queue
- Download errors are logged with full details
- Failed downloads don't affect other queued items

## Features

### User Interface
- **Clean, Modern GUI**: Built with Tkinter's ttk widgets
- **Real-time Progress**: Progress bar and percentage display
- **Download Speed**: Shows current download speed in MB/s
- **Detailed Logging**: Scrollable text area with download status
- **Queue Management**: Easy addition and removal of URLs

### Download Capabilities
- **Format Selection**: Automatic best quality selection
- **Audio Merging**: Videos include audio tracks
- **Retry Logic**: Automatic retries on network errors
- **File Naming**: Uses video title as filename
- **Error Recovery**: Continues with next item on failure

### Performance
- **Non-blocking UI**: Downloads run in separate thread
- **Sequential Processing**: Prevents overwhelming system resources
- **Memory Efficient**: Processes one video at a time

## Technical Details

### Download Configuration

The application uses the following yt-dlp options:

```python
ydl_opts = {
    'format': 'best[protocol!=m3u8][height<=720]/...',
    'outtmpl': '%(title)s.%(ext)s',
    'progress_hooks': [progress_hook],
    'noplaylist': True,
    'retries': 10,
    'fragment_retries': 10,
    'file_access_retries': 3,
}
```

### Threading Model

- Main thread: Handles GUI updates and user interactions
- Download thread: Processes downloads in background
- Thread-safe updates: Uses `root.after()` for GUI updates from download thread

### URL Validation

Basic validation checks for:
- `youtube.com` domain
- `youtu.be` domain
- Full validation performed by yt-dlp during download

## Troubleshooting

### Common Issues

1. **"Please select a download folder first"**
   - Solution: Click "Browse" and select a folder before starting downloads

2. **"Invalid YouTube URL"**
   - Solution: Ensure URL is a valid YouTube video or playlist URL
   - Check for typos or incomplete URLs

3. **Downloads fail immediately**
   - Solution: Check internet connection
   - Verify yt-dlp is up to date: `pip install --upgrade yt-dlp`
   - Some videos may be region-restricted or unavailable

4. **Application freezes during download**
   - Solution: This shouldn't happen due to threading, but if it does:
     - Check system resources
     - Restart the application
     - Try downloading fewer items at once

5. **Videos download but won't play**
   - Solution: The application merges video and audio automatically
   - If issues persist, try updating yt-dlp
   - Some formats may require codec updates

### Error Messages

- **"Download stopped by user"**: Normal when using Stop button
- **"Error extracting info"**: URL may be invalid or video unavailable
- **"Failed to download"**: Check internet connection and video availability

### Getting Help

1. Check the progress log for detailed error messages
2. Verify yt-dlp is up to date
3. Test with a simple, known-good YouTube URL
4. Check system requirements and Python version

## Development

### Project Structure
```
Video-Downloader/
├── main.py              # Main application code
├── requirements.txt     # Python dependencies
├── README.md           # Project overview
├── docs/               # Documentation
│   └── README.md       # This file
├── venv/               # Virtual environment (ignored)
└── .gitignore          # Git ignore rules
```

### Code Style
- Follow PEP 8 Python style guide
- Use descriptive variable names
- Add comments for complex logic
- Keep functions focused and single-purpose

### Extending the Application

#### Adding New Features

1. **Quality Selection**
   - Modify `download_single_video()` method
   - Update format string in `ydl_opts`

2. **Download Location per Video**
   - Add folder selection per queue item
   - Modify queue data structure

3. **Parallel Downloads**
   - Modify `process_queue()` to use multiple threads
   - Add thread pool management

4. **Export Queue**
   - Add save/load queue functionality
   - Use JSON or pickle for serialization

### Testing

Manual testing checklist:
- [ ] Single video download
- [ ] Playlist download
- [ ] Queue management (add/remove/clear)
- [ ] Progress tracking
- [ ] Error handling
- [ ] Stop functionality
- [ ] Folder selection

### Dependencies

- **yt-dlp**: Video downloading (MIT License)
- **tkinter**: GUI framework (Python standard library)

### License

Check the main repository for license information.

## Version History

- **v1.0**: Initial release with basic download functionality
  - Single video downloads
  - Playlist support
  - GUI interface
  - Progress tracking

---

For more information, see the main [README.md](../README.md) file.

