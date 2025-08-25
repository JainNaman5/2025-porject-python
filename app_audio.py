# import pdfplumber  # pip install pdfplumber
# import pyttsx3     # pip install pyttsx3
# import tkinter as tk
# from tkinter import filedialog, messagebox, ttk
# import threading
# import re

# class SimpleAudiobookConverter:
#     def __init__(self):
#         # Initialize TTS engine
#         self.engine = pyttsx3.init()
#         self.current_text = ""
#         self.is_playing = False
        
#         # Create GUI
#         self.root = tk.Tk()
#         self.root.title("Simple PDF to Audiobook Converter")
#         self.root.geometry("600x500")
        
#         self.setup_ui()
    
#     def setup_ui(self):
#         # File selection
#         ttk.Button(self.root, text="Select PDF File", command=self.select_pdf).pack(pady=10)
        
#         self.file_label = ttk.Label(self.root, text="No file selected")
#         self.file_label.pack(pady=5)
        
#         # Speed control
#         speed_frame = ttk.Frame(self.root)
#         speed_frame.pack(pady=10)
        
#         ttk.Label(speed_frame, text="Speed:").pack(side=tk.LEFT)
#         self.speed_var = tk.IntVar(value=200)
#         ttk.Scale(speed_frame, from_=100, to=300, variable=self.speed_var, 
#                  orient=tk.HORIZONTAL, length=200).pack(side=tk.LEFT, padx=10)
#         self.speed_label = ttk.Label(speed_frame, text="200 WPM")
#         self.speed_label.pack(side=tk.LEFT)
        
#         # Control buttons
#         button_frame = ttk.Frame(self.root)
#         button_frame.pack(pady=20)
        
#         ttk.Button(button_frame, text="Play Audio", command=self.play_audio).pack(side=tk.LEFT, padx=5)
#         ttk.Button(button_frame, text="Stop Audio", command=self.stop_audio).pack(side=tk.LEFT, padx=5)
#         ttk.Button(button_frame, text="Save as WAV", command=self.save_audio).pack(side=tk.LEFT, padx=5)
        
#         # Text preview
#         ttk.Label(self.root, text="Text Preview:").pack(anchor=tk.W, padx=20, pady=(20,5))
#         self.text_area = tk.Text(self.root, height=15, width=70, wrap=tk.WORD)
#         self.text_area.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
#         # Status
#         self.status = ttk.Label(self.root, text="Ready")
#         self.status.pack(pady=5)
        
#         # Update speed label
#         self.speed_var.trace('w', self.update_speed_label)
    
#     def update_speed_label(self, *args):
#         self.speed_label.config(text=f"{self.speed_var.get()} WPM")
    
#     def select_pdf(self):
#         file_path = filedialog.askopenfilename(
#             title="Select PDF File",
#             filetypes=[("PDF files", "*.pdf")]
#         )
        
#         if file_path:
#             self.file_label.config(text=f"Selected: {file_path.split('/')[-1]}")
#             self.extract_text(file_path)
    
#     def extract_text(self, pdf_path):
#         try:
#             self.status.config(text="Extracting text...")
#             self.root.update()
            
#             # Open PDF and extract text using pdfplumber
#             text = ""
            
#             with pdfplumber.open(pdf_path) as pdf:
#                 for page_num, page in enumerate(pdf.pages, 1):
#                     page_text = page.extract_text()
#                     if page_text and page_text.strip():
#                         text += f"Page {page_num}:\n{page_text}\n\n"
            
#             if not text.strip():
#                 raise Exception("No text found in PDF")
            
#             # Clean text
#             text = self.clean_text(text)
#             self.current_text = text
            
#             # Display in text area
#             self.text_area.delete(1.0, tk.END)
#             self.text_area.insert(1.0, text)
            
#             word_count = len(text.split())
#             self.status.config(text=f"Ready - {word_count} words extracted")
            
#         except Exception as e:
#             messagebox.showerror("Error", f"Failed to extract text: {str(e)}")
#             self.status.config(text="Error extracting text")
    
#     def clean_text(self, text):
#         # Remove extra whitespace
#         text = re.sub(r'\s+', ' ', text)
#         # Remove special characters that cause TTS issues
#         text = re.sub(r'[^\w\s.,!?;:()\-]', '', text)
#         return text.strip()
    
#     def play_audio(self):
#         if not self.current_text:
#             messagebox.showwarning("Warning", "No text to play. Please select a PDF first.")
#             return
        
#         if self.is_playing:
#             messagebox.showinfo("Info", "Audio is already playing")
#             return
        
#         # Set TTS properties
#         self.engine.setProperty('rate', self.speed_var.get())
        
#         def play_thread():
#             try:
#                 self.is_playing = True
#                 self.status.config(text="Playing audio...")
#                 self.engine.say(self.current_text)
#                 self.engine.runAndWait()
#                 self.is_playing = False
#                 self.status.config(text="Playback finished")
#             except Exception as e:
#                 self.is_playing = False
#                 messagebox.showerror("Error", f"Playback error: {str(e)}")
#                 self.status.config(text="Playback error")
        
#         threading.Thread(target=play_thread, daemon=True).start()
    
#     def stop_audio(self):
#         if self.is_playing:
#             self.engine.stop()
#             self.is_playing = False
#             self.status.config(text="Playback stopped")
#         else:
#             messagebox.showinfo("Info", "No audio is playing")
    
#     def save_audio(self):
#         if not self.current_text:
#             messagebox.showwarning("Warning", "No text to save. Please select a PDF first.")
#             return
        
#         file_path = filedialog.asksaveasfilename(
#             title="Save Audio As",
#             defaultextension=".wav",
#             filetypes=[("WAV files", "*.wav")]
#         )
        
#         if file_path:
#             try:
#                 self.status.config(text="Saving audio...")
#                 self.root.update()
                
#                 # Set TTS properties
#                 self.engine.setProperty('rate', self.speed_var.get())
                
#                 # Save to file
#                 self.engine.save_to_file(self.current_text, file_path)
#                 self.engine.runAndWait()
                
#                 messagebox.showinfo("Success", f"Audio saved to {file_path}")
#                 self.status.config(text="Audio saved successfully")
                
#             except Exception as e:
#                 messagebox.showerror("Error", f"Failed to save audio: {str(e)}")
#                 self.status.config(text="Error saving audio")
    
#     def run(self):
#         self.root.mainloop()

# # Main execution
# if __name__ == "__main__":
#     app = SimpleAudiobookConverter()
#     app.run()



import pdfplumber  # pip install pdfplumber
import pyttsx3     # pip install pyttsx3
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import re
import time

class IntuitiveAudiobookConverter:
    def __init__(self):
        # Initialize TTS engine
        self.engine = pyttsx3.init()
        self.current_text = ""
        self.is_playing = False
        self.is_paused = False
        self.play_thread = None
        self.pause_event = threading.Event()
        self.stop_event = threading.Event()
        
        # Create GUI
        self.root = tk.Tk()
        self.root.title("📚 PDF to Audiobook Converter")
        self.root.geometry("800x650")
        self.root.configure(bg='#f0f0f0')
        
        # Configure style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.setup_ui()
    
    def setup_ui(self):
        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = tk.Label(main_frame, text="📚 PDF to Audiobook Converter", 
                              font=('Arial', 18, 'bold'), bg='#f0f0f0', fg='#2c3e50')
        title_label.pack(pady=(0, 20))
        
        # Step 1: File Selection
        self.create_file_section(main_frame)
        
        # Step 2: Audio Settings
        self.create_settings_section(main_frame)
        
        # Step 3: Controls
        self.create_controls_section(main_frame)
        
        # Step 4: Text Preview
        self.create_preview_section(main_frame)
        
        # Status Bar
        self.create_status_section(main_frame)
    
    def create_file_section(self, parent):
        # File selection frame with improved styling
        file_frame = ttk.LabelFrame(parent, text="📁 Step 1: Select PDF File", padding="15")
        file_frame.pack(fill=tk.X, pady=(0, 15))
        
        file_container = ttk.Frame(file_frame)
        file_container.pack(fill=tk.X)
        
        self.select_btn = ttk.Button(file_container, text="📂 Browse PDF File", 
                                   command=self.select_pdf, width=20)
        self.select_btn.pack(side=tk.LEFT)
        
        self.file_label = ttk.Label(file_container, text="No file selected", 
                                   foreground='gray')
        self.file_label.pack(side=tk.LEFT, padx=(15, 0))
        
        # File info
        self.file_info = ttk.Label(file_frame, text="", foreground='#7f8c8d')
        self.file_info.pack(anchor=tk.W, pady=(10, 0))
    
    def create_settings_section(self, parent):
        # Audio settings with better layout
        settings_frame = ttk.LabelFrame(parent, text="🎛️ Step 2: Audio Settings", padding="15")
        settings_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Voice selection
        voice_frame = ttk.Frame(settings_frame)
        voice_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(voice_frame, text="🎤 Voice:", width=12).pack(side=tk.LEFT)
        self.voice_var = tk.StringVar()
        self.voice_combo = ttk.Combobox(voice_frame, textvariable=self.voice_var, 
                                       width=25, state="readonly")
        self.voice_combo.pack(side=tk.LEFT, padx=(5, 0))
        
        # Speed control with visual feedback
        speed_frame = ttk.Frame(settings_frame)
        speed_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(speed_frame, text="⚡ Speed:", width=12).pack(side=tk.LEFT)
        self.speed_var = tk.IntVar(value=200)
        self.speed_scale = ttk.Scale(speed_frame, from_=100, to=350, 
                                   variable=self.speed_var, orient=tk.HORIZONTAL, 
                                   length=200, command=self.update_speed)
        self.speed_scale.pack(side=tk.LEFT, padx=(5, 10))
        
        self.speed_label = ttk.Label(speed_frame, text="200 WPM", width=10)
        self.speed_label.pack(side=tk.LEFT)
        
        # Volume control
        volume_frame = ttk.Frame(settings_frame)
        volume_frame.pack(fill=tk.X)
        
        ttk.Label(volume_frame, text="🔊 Volume:", width=12).pack(side=tk.LEFT)
        self.volume_var = tk.DoubleVar(value=0.8)
        self.volume_scale = ttk.Scale(volume_frame, from_=0.1, to=1.0, 
                                    variable=self.volume_var, orient=tk.HORIZONTAL, 
                                    length=200, command=self.update_volume)
        self.volume_scale.pack(side=tk.LEFT, padx=(5, 10))
        
        self.volume_label = ttk.Label(volume_frame, text="80%", width=10)
        self.volume_label.pack(side=tk.LEFT)
        
        # Load voices
        self.load_voices()
    
    def create_controls_section(self, parent):
        # Control buttons with modern styling
        controls_frame = ttk.LabelFrame(parent, text="🎮 Step 3: Playback Controls", padding="15")
        controls_frame.pack(fill=tk.X, pady=(0, 15))
        
        button_frame = ttk.Frame(controls_frame)
        button_frame.pack()
        
        # Create buttons with better styling
        self.play_btn = ttk.Button(button_frame, text="▶️ Play", 
                                 command=self.play_audio, width=12)
        self.play_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        self.pause_btn = ttk.Button(button_frame, text="⏸️ Pause", 
                                  command=self.pause_resume_audio, width=12, 
                                  state=tk.DISABLED)
        self.pause_btn.pack(side=tk.LEFT, padx=5)
        
        self.stop_btn = ttk.Button(button_frame, text="⏹️ Stop", 
                                 command=self.stop_audio, width=12, 
                                 state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        self.save_btn = ttk.Button(button_frame, text="💾 Save WAV", 
                                 command=self.save_audio, width=12)
        self.save_btn.pack(side=tk.LEFT, padx=(5, 0))
        
        # Progress bar
        progress_frame = ttk.Frame(controls_frame)
        progress_frame.pack(fill=tk.X, pady=(15, 0))
        
        ttk.Label(progress_frame, text="📊 Progress:").pack(anchor=tk.W)
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                          length=400, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=(5, 0))
    
    def create_preview_section(self, parent):
        # Text preview with better formatting
        preview_frame = ttk.LabelFrame(parent, text="📖 Step 4: Text Preview", padding="15")
        preview_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Text area with scrollbar
        text_frame = ttk.Frame(preview_frame)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        self.text_area = tk.Text(text_frame, height=12, width=80, wrap=tk.WORD,
                               font=('Arial', 10), padx=10, pady=10,
                               bg='white', fg='#2c3e50')
        scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=self.text_area.yview)
        self.text_area.configure(yscrollcommand=scrollbar.set)
        
        self.text_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Add placeholder text
        self.text_area.insert(1.0, "📄 Select a PDF file to see the extracted text here...\n\n"
                                   "✨ Tips:\n"
                                   "• Choose clear PDFs for better text extraction\n"
                                   "• Adjust speed and volume to your preference\n"
                                   "• Use pause/resume for better control\n"
                                   "• Save as WAV for offline listening")
        self.text_area.config(state=tk.DISABLED)
    
    def create_status_section(self, parent):
        # Status bar with icons
        status_frame = ttk.Frame(parent)
        status_frame.pack(fill=tk.X)
        
        self.status_label = ttk.Label(status_frame, text="🟢 Ready - Select a PDF file to begin", 
                                    font=('Arial', 9))
        self.status_label.pack(side=tk.LEFT)
        
        # Word count display
        self.word_count_label = ttk.Label(status_frame, text="", font=('Arial', 9))
        self.word_count_label.pack(side=tk.RIGHT)
    
    def load_voices(self):
        """Load available TTS voices"""
        try:
            voices = self.engine.getProperty('voices')
            voice_names = []
            for voice in voices:
                if voice.name:
                    # Clean up voice names for better display
                    name = voice.name.replace('Microsoft', '').strip()
                    voice_names.append(name)
            
            self.voice_combo['values'] = voice_names
            if voice_names:
                self.voice_combo.set(voice_names[0])
        except:
            self.voice_combo['values'] = ['Default Voice']
            self.voice_combo.set('Default Voice')
    
    def update_speed(self, value=None):
        speed = int(self.speed_var.get())
        self.speed_label.config(text=f"{speed} WPM")
        if speed < 150:
            self.speed_label.config(foreground='#e74c3c')  # Red for slow
        elif speed > 250:
            self.speed_label.config(foreground='#f39c12')  # Orange for fast
        else:
            self.speed_label.config(foreground='#27ae60')  # Green for normal
    
    def update_volume(self, value=None):
        volume = int(self.volume_var.get() * 100)
        self.volume_label.config(text=f"{volume}%")
    
    def select_pdf(self):
        file_path = filedialog.askopenfilename(
            title="Select PDF File",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
            initialdir="."
        )
        
        if file_path:
            filename = file_path.split('/')[-1]
            self.file_label.config(text=f"✅ {filename}", foreground='#27ae60')
            
            # Show file info
            try:
                import os
                size = os.path.getsize(file_path)
                size_mb = size / (1024 * 1024)
                self.file_info.config(text=f"📊 File size: {size_mb:.1f} MB")
            except:
                self.file_info.config(text="")
            
            self.extract_text(file_path)
    
    def extract_text(self, pdf_path):
        def extract_worker():
            try:
                self.status_label.config(text="🔄 Extracting text from PDF...")
                self.root.update()
                
                text = ""
                with pdfplumber.open(pdf_path) as pdf:
                    total_pages = len(pdf.pages)
                    
                    for page_num, page in enumerate(pdf.pages, 1):
                        # Update progress
                        progress = (page_num / total_pages) * 50  # 50% for extraction
                        self.progress_var.set(progress)
                        self.root.update()
                        
                        page_text = page.extract_text()
                        if page_text and page_text.strip():
                            text += page_text + "\n\n"
                
                if not text.strip():
                    raise Exception("No text found in PDF - might be image-based")
                
                # Clean and process text
                self.status_label.config(text="🧹 Processing text...")
                self.progress_var.set(75)
                self.root.update()
                
                text = self.clean_text(text)
                self.current_text = text
                
                # Display in text area
                self.text_area.config(state=tk.NORMAL)
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(1.0, text)
                self.text_area.config(state=tk.DISABLED)
                
                # Update status and word count
                word_count = len(text.split())
                estimated_time = self.estimate_time(word_count)
                
                self.progress_var.set(100)
                self.status_label.config(text="✅ Text extracted successfully!")
                self.word_count_label.config(text=f"📝 {word_count:,} words • ⏱️ ~{estimated_time}")
                
                # Enable play button
                self.play_btn.config(state=tk.NORMAL)
                
            except Exception as e:
                self.progress_var.set(0)
                self.status_label.config(text=f"❌ Error: {str(e)}")
                messagebox.showerror("Extraction Error", f"Failed to extract text:\n{str(e)}")
        
        # Run extraction in thread to keep UI responsive
        threading.Thread(target=extract_worker, daemon=True).start()
    
    def clean_text(self, text):
        # Enhanced text cleaning
        text = re.sub(r'\s+', ' ', text)  # Multiple spaces to single
        text = re.sub(r'\n+', '\n', text)  # Multiple newlines to single
        text = re.sub(r'[^\w\s.,!?;:()\-"\']', ' ', text)  # Remove special chars
        text = re.sub(r'\b\d+\b', '', text)  # Remove isolated numbers (page numbers)
        return text.strip()
    
    def estimate_time(self, word_count):
        """Estimate reading time"""
        minutes = word_count / self.speed_var.get()
        if minutes < 1:
            return f"{int(minutes * 60)}s"
        elif minutes < 60:
            return f"{int(minutes)}m {int((minutes % 1) * 60)}s"
        else:
            hours = int(minutes // 60)
            mins = int(minutes % 60)
            return f"{hours}h {mins}m"
    
    def apply_settings(self):
        """Apply current audio settings"""
        try:
            # Set voice
            voices = self.engine.getProperty('voices')
            selected_voice = self.voice_var.get()
            for voice in voices:
                if selected_voice in voice.name:
                    self.engine.setProperty('voice', voice.id)
                    break
            
            # Set rate and volume
            self.engine.setProperty('rate', self.speed_var.get())
            self.engine.setProperty('volume', self.volume_var.get())
        except Exception as e:
            print(f"Settings error: {e}")
    
    def play_audio(self):
        if not self.current_text:
            messagebox.showwarning("⚠️ Warning", "No text to play!\nPlease select a PDF file first.")
            return
        
        if self.is_playing and not self.is_paused:
            messagebox.showinfo("ℹ️ Info", "Audio is already playing")
            return
        
        # Reset events
        self.stop_event.clear()
        self.pause_event.set()  # Start unpaused
        
        def play_worker():
            try:
                self.is_playing = True
                self.is_paused = False
                
                # Update UI
                self.play_btn.config(state=tk.DISABLED)
                self.pause_btn.config(state=tk.NORMAL)
                self.stop_btn.config(state=tk.NORMAL)
                self.status_label.config(text="🎵 Playing audio...")
                
                self.apply_settings()
                
                # Split text into sentences for better pause control
                sentences = re.split(r'[.!?]+', self.current_text)
                total_sentences = len(sentences)
                
                for i, sentence in enumerate(sentences):
                    if self.stop_event.is_set():
                        break
                    
                    # Wait if paused
                    self.pause_event.wait()
                    
                    if sentence.strip():
                        self.engine.say(sentence.strip())
                        self.engine.runAndWait()
                        
                        # Update progress
                        progress = ((i + 1) / total_sentences) * 100
                        self.progress_var.set(progress)
                
                # Playback finished
                self.is_playing = False
                self.play_btn.config(state=tk.NORMAL, text="▶️ Play")
                self.pause_btn.config(state=tk.DISABLED, text="⏸️ Pause")
                self.stop_btn.config(state=tk.DISABLED)
                self.status_label.config(text="✅ Playback completed!")
                self.progress_var.set(0)
                
            except Exception as e:
                self.is_playing = False
                self.play_btn.config(state=tk.NORMAL)
                self.pause_btn.config(state=tk.DISABLED)
                self.stop_btn.config(state=tk.DISABLED)
                self.status_label.config(text=f"❌ Playback error: {str(e)}")
                messagebox.showerror("Playback Error", f"Audio playback failed:\n{str(e)}")
        
        self.play_thread = threading.Thread(target=play_worker, daemon=True)
        self.play_thread.start()
    
    def pause_resume_audio(self):
        if not self.is_playing:
            return
        
        if self.is_paused:
            # Resume
            self.pause_event.set()
            self.is_paused = False
            self.pause_btn.config(text="⏸️ Pause")
            self.status_label.config(text="🎵 Resumed playback...")
        else:
            # Pause
            self.pause_event.clear()
            self.is_paused = True
            self.pause_btn.config(text="▶️ Resume")
            self.status_label.config(text="⏸️ Playback paused")
    
    def stop_audio(self):
        if self.is_playing:
            self.stop_event.set()
            self.pause_event.set()  # Unpause to allow stop
            
            try:
                self.engine.stop()
            except:
                pass
            
            self.is_playing = False
            self.is_paused = False
            
            # Update UI
            self.play_btn.config(state=tk.NORMAL, text="▶️ Play")
            self.pause_btn.config(state=tk.DISABLED, text="⏸️ Pause")
            self.stop_btn.config(state=tk.DISABLED)
            self.status_label.config(text="⏹️ Playback stopped")
            self.progress_var.set(0)
    
    def save_audio(self):
        if not self.current_text:
            messagebox.showwarning("⚠️ Warning", "No text to save!\nPlease select a PDF file first.")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save Audio File",
            defaultextension=".wav",
            filetypes=[("WAV files", "*.wav"), ("MP3 files", "*.mp3"), ("All files", "*.*")],
            initialdir="."
        )
        
        if file_path:
            def save_worker():
                try:
                    self.status_label.config(text="💾 Saving audio file...")
                    self.progress_var.set(0)
                    self.root.update()
                    
                    self.apply_settings()
                    
                    # Simulate progress (since we can't track actual save progress)
                    for i in range(10):
                        self.progress_var.set(i * 10)
                        time.sleep(0.1)
                        self.root.update()
                    
                    self.engine.save_to_file(self.current_text, file_path)
                    self.engine.runAndWait()
                    
                    self.progress_var.set(100)
                    self.status_label.config(text="✅ Audio file saved successfully!")
                    
                    # Show success message with file info
                    filename = file_path.split('/')[-1]
                    messagebox.showinfo("💾 Success", f"Audio file saved as:\n📁 {filename}")
                    
                    self.progress_var.set(0)
                    
                except Exception as e:
                    self.progress_var.set(0)
                    self.status_label.config(text=f"❌ Save error: {str(e)}")
                    messagebox.showerror("Save Error", f"Failed to save audio:\n{str(e)}")
            
            threading.Thread(target=save_worker, daemon=True).start()
    
    def run(self):
        # Add window closing handler
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        if self.is_playing:
            self.stop_audio()
        self.root.destroy()

# Main execution
if __name__ == "__main__":
    app = IntuitiveAudiobookConverter()
    app.run()