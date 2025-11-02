import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import subprocess
import threading
import queue
from PIL import Image

class CompletelyFixedFileOrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Dockeep")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        self.root.configure(bg="#f0f0f0")
        
        # Set the window icon
        self.set_window_icon()
        
        # Variables
        self.folder_path = tk.StringVar()
        self.all_files = []
        self.filtered_files = []
        self.sort_option = tk.StringVar(value="name")  # Default sort by name
        self.last_folder = ""  # Track last selected folder to avoid redundant operations
        self.duration_cache = {}  # Cache for video durations
        
        # File format options
        self.format_options = {
            "All Files": ".*",
            "Text Files": ".txt",
            "Image Files": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
            "PDF Files": ".pdf",
            "Document Files": [".doc", ".docx", ".odt"],
            "Spreadsheet Files": [".xls", ".xlsx", ".csv"],
            "Presentation Files": [".ppt", ".pptx"],
            "Audio Files": [".mp3", ".wav", ".flac"],
            "Video Files": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
            "Archive Files": [".zip", ".rar", ".7z"],
            "Python Files": ".py"
        }
        
        self.setup_ui()
        
    def set_window_icon(self):
        """Set the window icon using file.png"""
        try:
            # Get the directory where the script is located
            script_dir = os.path.dirname(os.path.abspath(__file__))
            icon_path = os.path.join(script_dir, "file.png")
            
            # Check if the icon file exists
            if os.path.exists(icon_path):
                # For PNG icons, we need to convert to GIF or use PIL to create a compatible format
                # Let's first try to save as GIF temporarily
                gif_path = icon_path.replace('.png', '.gif')
                
                # Open the image using PIL and save as GIF
                img = Image.open(icon_path)
                # Resize the image to a suitable size for window icon
                img = img.resize((32, 32))
                img.save(gif_path)
                
                # Now use tkinter's PhotoImage
                photo = tk.PhotoImage(file=gif_path)
                # Set the window icon
                self.root.wm_iconphoto(True, photo)
                # Keep a reference to avoid garbage collection
                setattr(self.root, '_icon_image', photo)
                
                # Clean up temporary file
                os.remove(gif_path)
        except Exception as e:
            # If there's any error, silently continue without icon
            pass
        
    def setup_ui(self):
        # Main frame
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Configure grid weights for exact 50/50 split
        main_frame.columnconfigure(0, weight=1)  # Left panel (50%)
        main_frame.columnconfigure(1, weight=1)  # Preview panel (50%)
        main_frame.rowconfigure(0, weight=0)  # Title row
        main_frame.rowconfigure(1, weight=1)  # Content row
        
        # Title - Made more prominent and centered at the top
        title_frame = tk.Frame(main_frame, bg="#f0f0f0", padx=10, pady=10)
        title_frame.grid(row=0, column=0, columnspan=2, sticky="ew")
        title_frame.columnconfigure(0, weight=1)
        
        title_label = tk.Label(title_frame, text="File Organizer Made by Devesh", 
                              font=("Arial", 20, "bold"),
                              bg="#f0f0f0", fg="#333333")
        title_label.grid(row=0, column=0, pady=5, sticky="ew")
        
        # Content area - moved to row 1
        content_frame = tk.Frame(main_frame, bg="#f0f0f0")
        content_frame.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=5, pady=5)
        content_frame.columnconfigure(0, weight=1)  # Left panel (50%)
        content_frame.columnconfigure(1, weight=1)  # Preview panel (50%)
        content_frame.rowconfigure(0, weight=1)  # Full height for content
        
        # Left panel for all controls
        left_panel = tk.Frame(content_frame, bg="#f0f0f0")
        left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        left_panel.columnconfigure(0, weight=1)
        
        # Configure rows for left panel
        left_panel.rowconfigure(0, weight=0)  # Folder selection
        left_panel.rowconfigure(1, weight=0)  # Format filters
        left_panel.rowconfigure(2, weight=0)  # Sort options
        left_panel.rowconfigure(3, weight=0)  # File count
        left_panel.rowconfigure(4, weight=0)  # Save options
        left_panel.rowconfigure(5, weight=1)  # Spacer
        left_panel.rowconfigure(6, weight=0)  # Status bar
        
        # Folder selection section
        folder_frame = tk.LabelFrame(left_panel, text="Folder Selection", 
                                    font=("Arial", 11, "bold"),
                                    bg="#ffffff", fg="#333333",
                                    padx=10, pady=10)
        folder_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        folder_frame.columnconfigure(0, weight=1)
        
        tk.Label(folder_frame, text="Selected Folder:", 
                font=("Arial", 9, "bold"),
                bg="#ffffff", fg="#333333").grid(row=0, column=0, sticky="w")
        
        # Folder input frame
        folder_input_frame = tk.Frame(folder_frame, bg="#ffffff")
        folder_input_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=5)
        folder_input_frame.columnconfigure(0, weight=1)
        
        # Folder entry
        folder_entry = tk.Entry(folder_input_frame, 
                               textvariable=self.folder_path,
                               state="readonly",
                               font=("Arial", 9),
                               bg="#f8f8f8", fg="#333333",
                               relief=tk.SOLID, bd=1)
        folder_entry.grid(row=0, column=0, sticky="ew", padx=(0, 5))
        
        # Browse button
        browse_btn = tk.Button(folder_input_frame, 
                              text="Browse...",
                              font=("Arial", 9, "bold"),
                              bg="#4a6fa5", fg="white",
                              relief=tk.FLAT, padx=15,
                              command=self.browse_folder)
        browse_btn.grid(row=0, column=1)
        
        # Format selection section
        format_frame = tk.LabelFrame(left_panel, text="File Format Filters", 
                                    font=("Arial", 11, "bold"),
                                    bg="#ffffff", fg="#333333",
                                    padx=10, pady=10)
        format_frame.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        format_frame.columnconfigure(0, weight=1)
        
        # Create checkboxes for each format
        self.format_vars = {}
        checkbox_frame = tk.Frame(format_frame, bg="#ffffff")
        checkbox_frame.grid(row=0, column=0, sticky="w")
        checkbox_frame.columnconfigure(7, weight=1)  # Allow last column to expand
        
        # Put "All Files" first and select it by default
        all_files_var = tk.BooleanVar(value=True)
        self.format_vars["All Files"] = all_files_var
        
        all_files_chk = tk.Checkbutton(checkbox_frame, variable=all_files_var, 
                                      command=self.update_preview,
                                      bg="#ffffff", fg="#333333",
                                      font=("Arial", 9))
        all_files_chk.grid(row=0, column=0, sticky="w", padx=(0, 5))
        
        all_files_label = tk.Label(checkbox_frame, text="All Files", 
                                  bg="#ffffff", fg="#333333",
                                  font=("Arial", 9))
        all_files_label.grid(row=0, column=1, sticky="w", padx=(0, 15))
        
        col = 2
        row = 0
        for format_name in self.format_options:
            if format_name == "All Files":
                continue  # Already handled
                
            var = tk.BooleanVar()
            self.format_vars[format_name] = var
            
            chk = tk.Checkbutton(checkbox_frame, variable=var, 
                                command=self.update_preview,
                                bg="#ffffff", fg="#333333",
                                font=("Arial", 9))
            chk.grid(row=row, column=col, sticky="w", padx=(0, 5))
            
            label = tk.Label(checkbox_frame, text=format_name, 
                            bg="#ffffff", fg="#333333",
                            font=("Arial", 9))
            label.grid(row=row, column=col+1, sticky="w", padx=(0, 15))
            
            col += 2
            if col >= 8:  # Move to next row after 4 pairs
                col = 0
                row += 1
        
        # Select All button
        select_all_btn = tk.Button(format_frame, text="Select All", 
                                  font=("Arial", 9),
                                  bg="#e0e0e0", fg="#333333",
                                  relief=tk.FLAT, padx=10,
                                  command=self.select_all_formats)
        select_all_btn.grid(row=1, column=0, pady=(5, 0), sticky="w")
        
        # Sort options section
        sort_frame = tk.LabelFrame(left_panel, text="Sorting Options", 
                                  font=("Arial", 11, "bold"),
                                  bg="#ffffff", fg="#333333",
                                  padx=10, pady=10)
        sort_frame.grid(row=2, column=0, sticky="ew", pady=(0, 10))
        sort_frame.columnconfigure(0, weight=1)
        
        tk.Label(sort_frame, text="Sort files by:", 
                font=("Arial", 9, "bold"),
                bg="#ffffff", fg="#333333").grid(row=0, column=0, sticky="w")
        
        sort_options = [
            ("Name (A-Z)", "name"),
            ("Size (Smallest First)", "size"),
            ("Size (Largest First)", "size_desc"),
            ("Duration (Shortest First)", "duration"),
            ("Duration (Longest First)", "duration_desc")
        ]
        
        # Create a frame with a horizontal scrollbar for sorting options
        sort_canvas_frame = tk.Frame(sort_frame, bg="#ffffff")
        sort_canvas_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(5, 0))
        sort_canvas_frame.columnconfigure(0, weight=1)
        
        # Canvas for scrollable sorting options
        sort_canvas = tk.Canvas(sort_canvas_frame, bg="#ffffff", height=30, highlightthickness=0)
        sort_scrollbar = tk.Scrollbar(sort_canvas_frame, orient="horizontal", command=sort_canvas.xview)
        sort_scrollable_frame = tk.Frame(sort_canvas, bg="#ffffff")
        
        sort_scrollable_frame.bind(
            "<Configure>",
            lambda e: sort_canvas.configure(scrollregion=sort_canvas.bbox("all"))
        )
        
        sort_canvas.create_window((0, 0), window=sort_scrollable_frame, anchor="nw")
        sort_canvas.configure(xscrollcommand=sort_scrollbar.set)
        
        # Add radio buttons to the scrollable frame
        for i, (text, value) in enumerate(sort_options):
            rb = tk.Radiobutton(sort_scrollable_frame, text=text, variable=self.sort_option, 
                               value=value, command=self.update_preview,
                               bg="#ffffff", fg="#333333",
                               font=("Arial", 9))
            rb.pack(side=tk.LEFT, padx=(0, 15))
        
        sort_canvas.grid(row=0, column=0, sticky="ew")
        sort_scrollbar.grid(row=1, column=0, sticky="ew")
        
        # File count
        self.file_count_var = tk.StringVar(value="Files found: 0")
        file_count_label = tk.Label(left_panel, 
                                   textvariable=self.file_count_var,
                                   font=("Arial", 10, "bold"),
                                   bg="#f0f0f0", fg="#4a6fa5")
        file_count_label.grid(row=3, column=0, sticky="nw", pady=(0, 10))
        
        # Save options section
        save_frame = tk.LabelFrame(left_panel, text="Save Options", 
                                  font=("Arial", 11, "bold"),
                                  bg="#ffffff", fg="#333333",
                                  padx=10, pady=10)
        save_frame.grid(row=4, column=0, sticky="ew", pady=(0, 10))
        save_frame.columnconfigure(0, weight=1)
        save_frame.columnconfigure(1, weight=1)
        
        save_default_btn = tk.Button(save_frame, text="Save to Default Location", 
                                    font=("Arial", 9, "bold"),
                                    bg="#4a6fa5", fg="white",
                                    relief=tk.FLAT, padx=10,
                                    command=self.save_to_default)
        save_default_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        save_custom_btn = tk.Button(save_frame, text="Save with Custom Name", 
                                   font=("Arial", 9),
                                   bg="#e0e0e0", fg="#333333",
                                   relief=tk.FLAT, padx=10,
                                   command=self.save_with_custom_name)
        save_custom_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")
        
        # Spacer to push controls to top
        spacer = tk.Frame(left_panel, bg="#f0f0f0")
        spacer.grid(row=5, column=0, sticky="nsew")
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = tk.Label(left_panel, 
                             textvariable=self.status_var,
                             font=("Arial", 8),
                             bg="#e0e0e0", fg="#666666",
                             relief=tk.SUNKEN, anchor=tk.W,
                             padx=10, pady=5)
        status_bar.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(0, 0))
        
        # Right panel - dedicated entirely to file preview
        preview_frame = tk.LabelFrame(content_frame, text="File Preview", 
                                     font=("Arial", 11, "bold"),
                                     bg="#ffffff", fg="#333333",
                                     padx=10, pady=10)
        preview_frame.grid(row=0, column=1, sticky="nsew", padx=(5, 0))
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(1, weight=1)
        
        # Text widget with scrollbar for preview - takes full available space
        text_frame = tk.Frame(preview_frame, bg="#ffffff")
        text_frame.grid(row=1, column=0, sticky="nsew", pady=(5, 0))
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)
        
        self.preview_text = tk.Text(text_frame, 
                                   wrap=tk.WORD,
                                   font=("Consolas", 11),
                                   bg="#ffffff", fg="#333333",
                                   relief=tk.SOLID, bd=1,
                                   padx=15, pady=15)
        preview_scrollbar = tk.Scrollbar(text_frame, 
                                        orient=tk.VERTICAL, 
                                        command=self.preview_text.yview)
        self.preview_text.configure(yscrollcommand=preview_scrollbar.set)
        
        self.preview_text.grid(row=0, column=0, sticky="nsew")
        preview_scrollbar.grid(row=0, column=1, sticky="ns")
        
        # Show initial message
        self.preview_text.insert(tk.END, "Please select a folder to view files.\n")
        self.preview_text.config(state=tk.DISABLED)
        
    def browse_folder(self):
        self.status_var.set("Selecting folder...")
        folder_selected = filedialog.askdirectory()
        if folder_selected and folder_selected != self.last_folder:
            self.last_folder = folder_selected
            self.folder_path.set(folder_selected)
            self.status_var.set("Loading files...")
            self.root.update_idletasks()  # Update UI immediately
            # Use threading to prevent UI freezing
            threading.Thread(target=self.load_files, daemon=True).start()
        elif folder_selected == self.last_folder:
            self.status_var.set("Ready")
        else:
            self.status_var.set("Ready")
    
    def load_files(self):
        folder = self.folder_path.get()
        if not folder:
            self.root.after(0, lambda: self.status_var.set("Ready"))
            return
            
        try:
            # Load files in background thread
            all_files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
            all_files.sort()
            
            # Update UI in main thread
            self.root.after(0, self._update_files_ui, all_files)
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Failed to read folder: {str(e)}"))
            self.root.after(0, lambda: self.status_var.set("Error loading folder"))
    
    def _update_files_ui(self, files):
        """Update UI with loaded files"""
        self.all_files = files
        self.update_preview()
        self.status_var.set(f"Loaded {len(self.all_files)} files from folder")
    
    def select_all_formats(self):
        for var in self.format_vars.values():
            var.set(True)
        self.update_preview()
    
    def get_selected_formats(self):
        selected = []
        for format_name, var in self.format_vars.items():
            if var.get():
                format_value = self.format_options[format_name]
                if isinstance(format_value, list):
                    selected.extend(format_value)
                else:
                    selected.append(format_value)
        return selected
    
    def filter_files(self):
        if not self.folder_path.get():
            return []
            
        selected_formats = self.get_selected_formats()
        folder = self.folder_path.get()
        
        # Check if any checkboxes are selected
        any_format_selected = any(var.get() for var in self.format_vars.values())
        all_files_selected = self.format_vars.get("All Files", tk.BooleanVar()).get() if "All Files" in self.format_vars else False
        
        # If no formats are selected OR "All Files" is selected, show all files
        if not any_format_selected or all_files_selected or ".*" in selected_formats:
            try:
                files_with_details = []
                for f in self.all_files:
                    file_path = os.path.join(folder, f)
                    if os.path.isfile(file_path):  # Make sure it's a file
                        try:
                            size = os.path.getsize(file_path)
                        except:
                            size = 0  # Default to 0 if size can't be determined
                        files_with_details.append((f, size))
                return files_with_details
            except Exception as e:
                # Fallback: return files without sizes
                return [(f, 0) for f in self.all_files]
        else:
            files_with_details = []
            for file in self.all_files:
                for format_ext in selected_formats:
                    if file.lower().endswith(format_ext.lower()):
                        try:
                            file_path = os.path.join(folder, file)
                            if os.path.isfile(file_path):  # Make sure it's a file
                                try:
                                    size = os.path.getsize(file_path)
                                except:
                                    size = 0  # Default to 0 if size can't be determined
                                files_with_details.append((file, size))
                        except Exception as e:
                            files_with_details.append((file, 0))
                        break
            return files_with_details
    
    def get_video_duration(self, filename):
        """Get video duration using ffprobe (part of ffmpeg)"""
        # Check cache first
        if filename in self.duration_cache:
            return self.duration_cache[filename]
            
        try:
            folder = self.folder_path.get()
            if not folder:
                return -1
                
            file_path = os.path.join(folder, filename)
            
            # Check if file exists
            if not os.path.exists(file_path):
                return -1
            
            # Use ffprobe to get video duration with CSV format for easier parsing
            cmd = [
                "ffprobe", 
                "-v", "quiet", 
                "-show_entries", "format=duration", 
                "-of", "csv=p=0", 
                file_path
            ]
            
            # For Windows, prevent console window from appearing
            startupinfo = None
            if os.name == 'nt':  # Windows
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=5, startupinfo=startupinfo)
            if result.returncode == 0 and result.stdout.strip():
                # Parse the output to extract duration value
                output = result.stdout.strip()
                # Duration is returned in seconds as a plain number in CSV format
                duration = float(output)
                self.duration_cache[filename] = duration  # Cache the result
                return duration
            else:
                # If ffprobe fails (e.g., not a video file), return -1
                return -1
        except (subprocess.TimeoutExpired, subprocess.SubprocessError, ValueError) as e:
            # If ffprobe is not available or fails, return -1
            return -1
        except FileNotFoundError:
            # ffprobe not found
            return -2  # Special code for missing ffprobe
        except Exception as e:
            # For any other error, return -1
            return -1

    def _is_ffprobe_available(self):
        """Check if ffprobe is available in the system PATH"""
        try:
            # For Windows, prevent console window from appearing
            startupinfo = None
            if os.name == 'nt':  # Windows
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                
            result = subprocess.run(["ffprobe", "-version"], 
                                  capture_output=True, text=True, timeout=2, startupinfo=startupinfo)
            return result.returncode == 0
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False
    
    def format_duration(self, seconds):
        """Format duration in seconds to HH:MM:SS format"""
        if seconds <= 0:
            if seconds == -2:
                return "FFmpeg Required"
            elif seconds == -1:
                return "Unknown"
            else:
                return "N/A"
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{secs:02d}"
        else:
            return f"{minutes:02d}:{secs:02d}"
    
    def format_file_size(self, size_bytes):
        """Convert bytes to human readable format"""
        if size_bytes == 0:
            return "0 B"
        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        while size_bytes >= 1024 and i < len(size_names) - 1:
            size_bytes /= 1024.0
            i += 1
        return f"{size_bytes:.1f} {size_names[i]}"
    
    def update_preview(self):
        # Show loading message while processing
        self.preview_text.config(state="normal")
        self.preview_text.delete(1.0, tk.END)
        self.preview_text.insert(tk.END, "Loading files...\n")
        self.preview_text.config(state="disabled")
        self.status_var.set("Filtering files...")
        
        # Process in a separate thread to avoid GUI freezing
        threading.Thread(target=self._update_preview_thread, daemon=True).start()
    
    def _update_preview_thread(self):
        sort_by = self.sort_option.get()
        files_data = self.filter_files()
        file_count = len(files_data)
        
        # For duration sorting, we might need to fetch durations
        if sort_by in ["duration", "duration_desc"]:
            # Process durations in background
            self._fetch_durations_in_background(files_data)
        
        # Update GUI in main thread
        self.root.after(0, self._update_preview_gui, files_data, file_count, sort_by)
    
    def _fetch_durations_in_background(self, files_data):
        """Fetch video durations in background without blocking GUI"""
        for item in files_data:
            file = item[0]
            # Check if it's a video file and not already in cache
            if self._is_video_file(file) and file not in self.duration_cache:
                duration = self.get_video_duration(file)
                self.duration_cache[file] = duration
    
    def _is_video_file(self, filename):
        """Check if a file is a video file based on its extension"""
        video_extensions = [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"]
        return any(filename.lower().endswith(ext) for ext in video_extensions)
    
    def _update_preview_gui(self, files_data, file_count, sort_by):
        """Update the GUI with the processed data"""
        self.file_count_var.set(f"Files found: {file_count}")
        
        # Update preview text
        self.preview_text.config(state="normal")
        self.preview_text.delete(1.0, tk.END)
        
        if files_data:
            # Sort files based on selected option
            if sort_by == "name":
                # Sort by name (default)
                files_data.sort(key=lambda x: x[0].lower())
            elif sort_by == "size":
                # Sort by size (smallest first)
                files_data.sort(key=lambda x: x[1])
            elif sort_by == "size_desc":
                # Sort by size (largest first)
                files_data.sort(key=lambda x: x[1], reverse=True)
            elif sort_by == "duration":
                # For duration sorting, we need to fetch durations for video files
                for item in files_data:
                    file = item[0]
                    if self._is_video_file(file) and file not in self.duration_cache:
                        duration = self.get_video_duration(file)
                        self.duration_cache[file] = duration
                # Sort by duration (shortest first), with non-video files at the end
                files_data.sort(key=lambda x: self.duration_cache.get(x[0], float('inf')) if self._is_video_file(x[0]) else float('inf'))
            elif sort_by == "duration_desc":
                # For duration sorting, we need to fetch durations for video files
                for item in files_data:
                    file = item[0]
                    if self._is_video_file(file) and file not in self.duration_cache:
                        duration = self.get_video_duration(file)
                        self.duration_cache[file] = duration
                # Sort by duration (longest first), with non-video files at the end
                files_data.sort(key=lambda x: self.duration_cache.get(x[0], -1) if self._is_video_file(x[0]) else -1, reverse=True)
            
            if sort_by == "name":
                # Show only file names when sorting by name
                for item in files_data:
                    file = item[0]  # Extract file name from tuple
                    self.preview_text.insert(tk.END, str(file) + "\n")
            elif sort_by in ["size", "size_desc"]:
                # Show file names with sizes when sorting by size
                for item in files_data:
                    file, size = item  # Extract file name and size from tuple
                    size_str = self.format_file_size(size)
                    self.preview_text.insert(tk.END, f"[{size_str}] {file}\n")
            elif sort_by in ["duration", "duration_desc"]:
                # Show file names with durations when sorting by duration
                # Check if we have any video files to determine if we should show a message about ffprobe
                has_video_files = any(self._is_video_file(item[0]) for item in files_data)
                has_valid_durations = any(
                    self._is_video_file(item[0]) and 
                    item[0] in self.duration_cache and 
                    self.duration_cache[item[0]] >= 0 
                    for item in files_data
                )
                
                # If we have video files but no valid durations, check if ffprobe is available
                if has_video_files and not has_valid_durations:
                    ffprobe_available = self._is_ffprobe_available()
                    
                    if not ffprobe_available:
                        self.preview_text.insert(tk.END, "Note: Video durations require 'ffprobe' (part of ffmpeg) to be installed.\n")
                        self.preview_text.insert(tk.END, "Please install ffmpeg and ensure ffprobe is in your system PATH.\n\n")
                
                for item in files_data:
                    file, size = item
                    # Try to get cached duration or fetch it
                    if self._is_video_file(file):
                        if file in self.duration_cache:
                            duration = self.duration_cache[file]
                            duration_str = self.format_duration(duration)
                            self.preview_text.insert(tk.END, f"[{duration_str}] {file}\n")
                        else:
                            # Fetch duration now
                            duration = self.get_video_duration(file)
                            self.duration_cache[file] = duration
                            duration_str = self.format_duration(duration)
                            self.preview_text.insert(tk.END, f"[{duration_str}] {file}\n")
                    else:
                        self.preview_text.insert(tk.END, f"[N/A] {file}\n")
        else:
            self.preview_text.insert(tk.END, "No files match the selected formats.\n")
            
        self.preview_text.config(state="disabled")
        self.status_var.set(f"Ready - {file_count} files displayed")

    def is_video_file(self, filename):
        """Check if a file is a video file based on its extension"""
        video_extensions = [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"]
        return any(filename.lower().endswith(ext) for ext in video_extensions)
    
    def save_to_default(self):
        self.save_files(use_default=True)
    
    def save_with_custom_name(self):
        self.save_files(use_default=False)
    
    def save_files(self, use_default=True):
        if not self.folder_path.get():
            messagebox.showwarning("Warning", "Please select a folder first.")
            return
            
        files_data = self.filter_files()
        if not files_data:
            messagebox.showwarning("Warning", "No files to save. Please select at least one format.")
            return
            
        # Sort files based on selected option before saving
        sort_by = self.sort_option.get()
        if sort_by == "name":
            # Sort by name (default)
            files_data.sort(key=lambda x: x[0].lower())
        elif sort_by == "size":
            # Sort by size (smallest first)
            files_data.sort(key=lambda x: x[1])
        elif sort_by == "size_desc":
            # Sort by size (largest first)
            files_data.sort(key=lambda x: x[1], reverse=True)
        elif sort_by == "duration":
            # Sort by duration (shortest first)
            # For duration sorting, we need to fetch durations for video files
            for item in files_data:
                file = item[0]
                if self._is_video_file(file) and file not in self.duration_cache:
                    duration = self.get_video_duration(file)
                    self.duration_cache[file] = duration
            # Sort by duration, with non-video files at the end
            files_data.sort(key=lambda x: self.duration_cache.get(x[0], float('inf')) if self._is_video_file(x[0]) else float('inf'))
        elif sort_by == "duration_desc":
            # Sort by duration (longest first)
            # For duration sorting, we need to fetch durations for video files
            for item in files_data:
                file = item[0]
                if self._is_video_file(file) and file not in self.duration_cache:
                    duration = self.get_video_duration(file)
                    self.duration_cache[file] = duration
            # Sort by duration (descending), with non-video files at the end
            files_data.sort(key=lambda x: self.duration_cache.get(x[0], -1) if self._is_video_file(x[0]) else -1, reverse=True)
            
        try:
            if use_default:
                save_path = os.path.join(self.folder_path.get(), "filenames.txt")
            else:
                save_path = filedialog.asksaveasfilename(
                    initialdir=self.folder_path.get(),
                    title="Save File List",
                    defaultextension=".txt",
                    filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
                )
                if not save_path:  # User cancelled
                    return
            
            with open(save_path, "w") as f:
                if sort_by == "name":
                    # Save only file names when sorting by name
                    for item in files_data:
                        file = item[0]  # Extract file name from tuple
                        f.write(file + "\n")
                elif sort_by in ["size", "size_desc"]:
                    # Save file names with sizes when sorting by size
                    for item in files_data:
                        file, size = item  # Extract file name and size from tuple
                        size_str = self.format_file_size(size)
                        f.write(f"[{size_str}] {file}\n")
                elif sort_by in ["duration", "duration_desc"]:
                    # Save file names with durations when sorting by duration
                    for item in files_data:
                        file, size = item
                        if self._is_video_file(file):
                            if file in self.duration_cache:
                                duration = self.duration_cache[file]
                                duration_str = self.format_duration(duration)
                                f.write(f"[{duration_str}] {file}\n")
                            else:
                                # Fetch duration now
                                duration = self.get_video_duration(file)
                                self.duration_cache[file] = duration
                                duration_str = self.format_duration(duration)
                                f.write(f"[{duration_str}] {file}\n")
                        else:
                            f.write(f"[N/A] {file}\n")
            
            messagebox.showinfo("Success", f"File list saved successfully to:\n{save_path}")
            self.status_var.set(f"Saved to: {save_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")
            self.status_var.set("Error saving file")

def main():
    root = tk.Tk()
    app = CompletelyFixedFileOrganizerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()