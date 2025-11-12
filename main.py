import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import yt_dlp
import threading
import os
import re
import traceback


class YouTubeDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Video Downloader")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        
        # Download settings
        self.download_folder = ""
        self.download_queue = []
        self.downloading = False
        self.current_download_thread = None
        self.stop_download = False
        
        # Setup GUI
        self.setup_gui()
        
    def setup_gui(self):
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # Folder selection
        ttk.Label(main_frame, text="Download Folder:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.folder_var = tk.StringVar(value="No folder selected")
        folder_frame = ttk.Frame(main_frame)
        folder_frame.grid(row=0, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        folder_frame.columnconfigure(0, weight=1)
        
        self.folder_label = ttk.Label(folder_frame, textvariable=self.folder_var, relief=tk.SUNKEN, padding=5)
        self.folder_label.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        ttk.Button(folder_frame, text="Browse", command=self.select_folder).grid(row=0, column=1)
        
        # URL input
        ttk.Label(main_frame, text="YouTube URL:").grid(row=1, column=0, sticky=tk.W, pady=5)
        url_frame = ttk.Frame(main_frame)
        url_frame.grid(row=1, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        url_frame.columnconfigure(0, weight=1)
        
        self.url_entry = ttk.Entry(url_frame)
        self.url_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        self.url_entry.bind('<Return>', lambda e: self.add_url())
        
        ttk.Button(url_frame, text="Add URL", command=self.add_url).grid(row=0, column=1)
        
        # Queue display
        ttk.Label(main_frame, text="Download Queue:").grid(row=2, column=0, sticky=tk.W, pady=(10, 5))
        
        queue_frame = ttk.Frame(main_frame)
        queue_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        queue_frame.columnconfigure(0, weight=1)
        queue_frame.rowconfigure(0, weight=1)
        
        # Listbox with scrollbar for queue
        scrollbar = ttk.Scrollbar(queue_frame)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        self.queue_listbox = tk.Listbox(queue_frame, yscrollcommand=scrollbar.set, height=15)
        self.queue_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.config(command=self.queue_listbox.yview)
        
        # Remove button
        ttk.Button(main_frame, text="Remove Selected", command=self.remove_selected).grid(row=4, column=0, pady=5, sticky=tk.W)
        ttk.Button(main_frame, text="Clear Queue", command=self.clear_queue).grid(row=4, column=1, pady=5, sticky=tk.W)
        
        # Progress frame
        progress_frame = ttk.LabelFrame(main_frame, text="Download Progress", padding="10")
        progress_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        progress_frame.columnconfigure(0, weight=1)
        
        self.status_label = ttk.Label(progress_frame, text="Ready")
        self.status_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100, length=400)
        self.progress_bar.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        
        self.progress_text = scrolledtext.ScrolledText(progress_frame, height=6, wrap=tk.WORD, state=tk.DISABLED)
        self.progress_text.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5)
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=3, pady=10)
        
        self.start_button = ttk.Button(button_frame, text="Start Downloads", command=self.start_downloads)
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = ttk.Button(button_frame, text="Stop", command=self.stop_downloads, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
    def select_folder(self):
        folder = filedialog.askdirectory(title="Select Download Folder")
        if folder:
            self.download_folder = folder
            self.folder_var.set(folder)
            
    def is_valid_youtube_url(self, url):
        """Check if URL looks like a YouTube URL (basic check, yt-dlp will do full validation)"""
        url_lower = url.lower().strip()
        # Basic check - yt-dlp will handle the real validation
        return 'youtube.com' in url_lower or 'youtu.be' in url_lower
        
    def add_url(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("Warning", "Please enter a YouTube URL")
            return
            
        if not self.is_valid_youtube_url(url):
            messagebox.showerror("Error", "Invalid YouTube URL. Please enter a valid video or playlist URL.")
            return
            
        if url in self.download_queue:
            messagebox.showinfo("Info", "This URL is already in the queue")
            return
            
        self.download_queue.append(url)
        self.update_queue_display()
        self.url_entry.delete(0, tk.END)
        
    def remove_selected(self):
        selection = self.queue_listbox.curselection()
        if selection:
            index = selection[0]
            del self.download_queue[index]
            self.update_queue_display()
            
    def clear_queue(self):
        if self.download_queue:
            if messagebox.askyesno("Confirm", "Clear all items from the queue?"):
                self.download_queue = []
                self.update_queue_display()
                
    def update_queue_display(self):
        self.queue_listbox.delete(0, tk.END)
        for i, url in enumerate(self.download_queue, 1):
            # Truncate long URLs for display
            display_url = url if len(url) <= 80 else url[:77] + "..."
            self.queue_listbox.insert(tk.END, f"{i}. {display_url}")
            
    def log_progress(self, message):
        """Add message to progress text area (thread-safe)"""
        def _log():
            self.progress_text.config(state=tk.NORMAL)
            self.progress_text.insert(tk.END, message + "\n")
            self.progress_text.see(tk.END)
            self.progress_text.config(state=tk.DISABLED)
        self.root.after(0, _log)
        
    def update_status(self, message):
        """Update status label (thread-safe)"""
        def _update():
            self.status_label.config(text=message)
        self.root.after(0, _update)
        
    def progress_hook(self, d):
        """Progress hook for yt-dlp (thread-safe)"""
        if self.stop_download:
            raise Exception("Download stopped by user")
            
        if d['status'] == 'downloading':
            total = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
            downloaded = d.get('downloaded_bytes', 0)
            if total > 0:
                percent = (downloaded / total) * 100
                def _update_progress():
                    self.progress_var.set(percent)
                    speed = d.get('speed', 0)
                    if speed:
                        speed_str = f"{speed / 1024 / 1024:.2f} MB/s"
                    else:
                        speed_str = "Calculating..."
                    self.status_label.config(text=f"Downloading: {percent:.1f}% - {speed_str}")
                self.root.after(0, _update_progress)
        elif d['status'] == 'finished':
            def _finished():
                self.progress_var.set(100)
                self.status_label.config(text="Processing video...")
            self.root.after(0, _finished)
        elif d['status'] == 'error':
            self.log_progress(f"Error: {d.get('error', 'Unknown error')}")
            
    def download_single_video(self, video_url, output_path, video_num=None, total_videos=None):
        """Download a single video using yt-dlp"""
        try:
            ydl_opts = {
                # Format selector: avoid m3u8 protocol, prefer progressive formats
                'format': 'best[protocol!=m3u8][height<=720]/best[protocol!=m3u8][height<=480]/best[protocol!=m3u8][height<=360]/best[protocol!=m3u8]/18/22',
                'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                'progress_hooks': [self.progress_hook],
                'quiet': False,
                'no_warnings': False,
                'noplaylist': True,  # Don't treat as playlist
                'retries': 10,
                'fragment_retries': 10,
                'file_access_retries': 3,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Extract info first
                info = ydl.extract_info(video_url, download=False)
                video_title = info.get('title', 'Unknown')
                
                if video_num and total_videos:
                    self.log_progress(f"\n[{video_num}/{total_videos}] Downloading: {video_title}")
                else:
                    self.log_progress(f"\nDownloading: {video_title}")
                
                # Download the video
                ydl.download([video_url])
                self.log_progress(f"✓ Completed: {video_title}")
                return True
                
        except Exception as e:
            error_msg = str(e)
            if "Download stopped by user" in error_msg:
                raise
            else:
                if video_num and total_videos:
                    self.log_progress(f"✗ Failed to download video {video_num}: {error_msg}")
                else:
                    self.log_progress(f"✗ Error downloading {video_url}: {error_msg}")
                return False
    
    def download_video(self, url, output_path):
        """Download a single video or playlist - playlists download sequentially one at a time"""
        try:
            # First, check if it's a playlist
            ydl_opts_info = {
                'quiet': False,
                'no_warnings': False,
                'extract_flat': True,  # Fast extraction for playlist info
            }
            
            with yt_dlp.YoutubeDL(ydl_opts_info) as ydl:
                try:
                    info = ydl.extract_info(url, download=False)
                except Exception as e:
                    self.log_progress(f"✗ Error extracting info: {str(e)}")
                    raise
                
                if 'entries' in info:  # It's a playlist
                    playlist_title = info.get('title', 'Playlist')
                    self.log_progress(f"\n=== Processing Playlist: {playlist_title} ===")
                    
                    # Extract all video URLs from the playlist
                    video_urls = []
                    for entry in info.get('entries', []):
                        if entry and entry.get('url'):
                            video_urls.append(entry['url'])
                        elif entry and entry.get('id'):
                            video_urls.append(f"https://www.youtube.com/watch?v={entry['id']}")
                    
                    self.log_progress(f"Found {len(video_urls)} videos")
                    self.log_progress("Starting sequential downloads (one at a time)...\n")
                    
                    # Download each video sequentially, one at a time
                    successful = 0
                    failed = 0
                    
                    for i, video_url in enumerate(video_urls, 1):
                        if self.stop_download:
                            self.log_progress("\nDownloads stopped by user")
                            break
                        
                        if self.download_single_video(video_url, output_path, i, len(video_urls)):
                            successful += 1
                        else:
                            failed += 1
                    
                    self.log_progress(f"\n=== Playlist Complete ===")
                    self.log_progress(f"Successfully downloaded: {successful}")
                    if failed > 0:
                        self.log_progress(f"Failed: {failed}")
                    
                else:  # Single video
                    # Download single video
                    self.download_single_video(url, output_path)
                    
        except Exception as e:
            error_msg = str(e)
            if "Download stopped by user" in error_msg:
                self.log_progress("Download stopped by user")
            else:
                self.log_progress(f"✗ Error downloading {url}: {error_msg}")
                self.log_progress(f"Full error details:\n{traceback.format_exc()}")
                self.root.after(0, lambda: messagebox.showerror("Download Error", f"Failed to download:\n{url}\n\nError: {error_msg}\n\nCheck the progress log for details."))
                
    def process_queue(self):
        """Process the download queue in a separate thread"""
        if not self.download_folder:
            self.root.after(0, lambda: messagebox.showerror("Error", "Please select a download folder first"))
            self.downloading = False
            self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL))
            self.root.after(0, lambda: self.stop_button.config(state=tk.DISABLED))
            return
            
        if not os.path.exists(self.download_folder):
            self.root.after(0, lambda: messagebox.showerror("Error", "Selected folder does not exist"))
            self.downloading = False
            self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL))
            self.root.after(0, lambda: self.stop_button.config(state=tk.DISABLED))
            return
            
        self.log_progress("=== Starting Downloads ===")
        self.log_progress(f"Download folder: {self.download_folder}")
        self.log_progress(f"Total items in queue: {len(self.download_queue)}\n")
        
        for i, url in enumerate(self.download_queue, 1):
            if self.stop_download:
                self.log_progress("\n=== Downloads Stopped ===")
                break
                
            self.log_progress(f"\n[{i}/{len(self.download_queue)}] Processing: {url}")
            self.root.after(0, lambda: self.progress_var.set(0))
            
            try:
                self.download_video(url, self.download_folder)
            except Exception as e:
                self.log_progress(f"✗ Failed: {str(e)}")
                
        self.downloading = False
        self.stop_download = False
        self.root.after(0, lambda: self.progress_var.set(0))
        self.update_status("Ready")
        
        if not self.stop_download:
            self.log_progress("\n=== All Downloads Complete ===")
            self.root.after(0, lambda: messagebox.showinfo("Complete", "All downloads finished!"))
        else:
            self.log_progress("\n=== Downloads Cancelled ===")
            
        self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL))
        self.root.after(0, lambda: self.stop_button.config(state=tk.DISABLED))
        
    def start_downloads(self):
        if not self.download_queue:
            messagebox.showwarning("Warning", "Queue is empty. Please add URLs first.")
            return
            
        if not self.download_folder:
            messagebox.showerror("Error", "Please select a download folder first")
            return
            
        if self.downloading:
            messagebox.showinfo("Info", "Downloads are already in progress")
            return
            
        self.downloading = True
        self.stop_download = False
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.progress_text.config(state=tk.NORMAL)
        self.progress_text.delete(1.0, tk.END)
        self.progress_text.config(state=tk.DISABLED)
        
        # Start download in separate thread
        self.current_download_thread = threading.Thread(target=self.process_queue, daemon=True)
        self.current_download_thread.start()
        
    def stop_downloads(self):
        if self.downloading:
            self.stop_download = True
            self.log_progress("\nStopping downloads...")
            self.update_status("Stopping...")


def main():
    root = tk.Tk()
    app = YouTubeDownloader(root)
    root.mainloop()


if __name__ == "__main__":
    main()

