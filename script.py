# Create the main timer app file
timer_app_code = '''
import tkinter as tk
from tkinter import ttk
import threading
import time
from datetime import timedelta
import pygame
import os

class TimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Minimalist Timer")
        self.root.geometry("400x500")
        self.root.configure(bg="#1a1a1a")
        self.root.resizable(False, False)
        
        # Timer variables
        self.timer_running = False
        self.timer_paused = False
        self.remaining_time = 0
        self.timer_thread = None
        
        # Initialize pygame for sound
        pygame.mixer.init()
        
        # Style configuration
        self.setup_styles()
        
        # Create UI
        self.create_widgets()
        
        # Center the window
        self.center_window()
    
    def setup_styles(self):
        """Configure custom styles for ttk widgets"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles with dark theme and cyan accents
        style.configure('Title.TLabel', 
                       background='#1a1a1a', 
                       foreground='#00ffff', 
                       font=('Arial', 24, 'bold'))
        
        style.configure('Time.TLabel', 
                       background='#1a1a1a', 
                       foreground='#ffffff', 
                       font=('Courier', 48, 'bold'))
        
        style.configure('Input.TLabel', 
                       background='#1a1a1a', 
                       foreground='#cccccc', 
                       font=('Arial', 12))
        
        style.configure('Custom.TButton', 
                       background='#2d2d2d', 
                       foreground='#00ffff', 
                       borderwidth=1, 
                       focuscolor='none',
                       font=('Arial', 12, 'bold'))
        
        style.map('Custom.TButton',
                 background=[('active', '#404040'), ('pressed', '#1a1a1a')],
                 foreground=[('active', '#ffffff')])
        
        style.configure('Start.TButton', 
                       background='#00aa88', 
                       foreground='#ffffff', 
                       font=('Arial', 14, 'bold'))
        
        style.map('Start.TButton',
                 background=[('active', '#00ccaa'), ('pressed', '#008866')])
        
        style.configure('Stop.TButton', 
                       background='#aa0000', 
                       foreground='#ffffff', 
                       font=('Arial', 14, 'bold'))
        
        style.map('Stop.TButton',
                 background=[('active', '#cc0000'), ('pressed', '#880000')])
    
    def create_widgets(self):
        """Create and arrange all UI widgets"""
        # Main container
        main_frame = tk.Frame(self.root, bg="#1a1a1a")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = ttk.Label(main_frame, text="TIMER", style='Title.TLabel')
        title_label.pack(pady=(0, 30))
        
        # Time display
        self.time_display = ttk.Label(main_frame, text="00:00:00", style='Time.TLabel')
        self.time_display.pack(pady=(0, 40))
        
        # Input section
        input_frame = tk.Frame(main_frame, bg="#1a1a1a")
        input_frame.pack(pady=(0, 30))
        
        # Hours input
        hours_frame = tk.Frame(input_frame, bg="#1a1a1a")
        hours_frame.pack(side=tk.LEFT, padx=10)
        
        ttk.Label(hours_frame, text="Hours", style='Input.TLabel').pack()
        self.hours_var = tk.StringVar(value="0")
        hours_entry = tk.Entry(hours_frame, textvariable=self.hours_var, 
                              width=6, justify='center',
                              bg="#2d2d2d", fg="#ffffff", 
                              insertbackground="#00ffff",
                              font=('Arial', 14),
                              relief=tk.FLAT, bd=2)
        hours_entry.pack(pady=5)
        
        # Minutes input
        minutes_frame = tk.Frame(input_frame, bg="#1a1a1a")
        minutes_frame.pack(side=tk.LEFT, padx=10)
        
        ttk.Label(minutes_frame, text="Minutes", style='Input.TLabel').pack()
        self.minutes_var = tk.StringVar(value="5")
        minutes_entry = tk.Entry(minutes_frame, textvariable=self.minutes_var, 
                                width=6, justify='center',
                                bg="#2d2d2d", fg="#ffffff", 
                                insertbackground="#00ffff",
                                font=('Arial', 14),
                                relief=tk.FLAT, bd=2)
        minutes_entry.pack(pady=5)
        
        # Seconds input
        seconds_frame = tk.Frame(input_frame, bg="#1a1a1a")
        seconds_frame.pack(side=tk.LEFT, padx=10)
        
        ttk.Label(seconds_frame, text="Seconds", style='Input.TLabel').pack()
        self.seconds_var = tk.StringVar(value="0")
        seconds_entry = tk.Entry(seconds_frame, textvariable=self.seconds_var, 
                                width=6, justify='center',
                                bg="#2d2d2d", fg="#ffffff", 
                                insertbackground="#00ffff",
                                font=('Arial', 14),
                                relief=tk.FLAT, bd=2)
        seconds_entry.pack(pady=5)
        
        # Control buttons
        button_frame = tk.Frame(main_frame, bg="#1a1a1a")
        button_frame.pack(pady=20)
        
        self.start_button = ttk.Button(button_frame, text="START", 
                                      command=self.start_timer, 
                                      style='Start.TButton',
                                      width=12)
        self.start_button.pack(side=tk.LEFT, padx=10)
        
        self.pause_button = ttk.Button(button_frame, text="PAUSE", 
                                      command=self.pause_timer, 
                                      style='Custom.TButton',
                                      width=12)
        self.pause_button.pack(side=tk.LEFT, padx=10)
        
        self.stop_button = ttk.Button(button_frame, text="STOP", 
                                     command=self.stop_timer, 
                                     style='Stop.TButton',
                                     width=12)
        self.stop_button.pack(side=tk.LEFT, padx=10)
        
        # Quick preset buttons
        preset_frame = tk.Frame(main_frame, bg="#1a1a1a")
        preset_frame.pack(pady=20)
        
        ttk.Label(preset_frame, text="Quick Presets", style='Input.TLabel').pack(pady=(0, 10))
        
        presets = [("1 min", 0, 1, 0), ("5 min", 0, 5, 0), ("10 min", 0, 10, 0), 
                  ("25 min", 0, 25, 0), ("30 min", 0, 30, 0), ("1 hour", 1, 0, 0)]
        
        preset_buttons_frame = tk.Frame(preset_frame, bg="#1a1a1a")
        preset_buttons_frame.pack()
        
        for i, (label, h, m, s) in enumerate(presets):
            if i == 3:  # Start new row after 3 buttons
                preset_buttons_frame = tk.Frame(preset_frame, bg="#1a1a1a")
                preset_buttons_frame.pack(pady=5)
            
            btn = ttk.Button(preset_buttons_frame, text=label, 
                           command=lambda h=h, m=m, s=s: self.set_preset(h, m, s),
                           style='Custom.TButton',
                           width=8)
            btn.pack(side=tk.LEFT, padx=5)
    
    def center_window(self):
        """Center the window on the screen"""
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.root.winfo_screenheight() // 2) - (500 // 2)
        self.root.geometry(f"400x500+{x}+{y}")
    
    def set_preset(self, hours, minutes, seconds):
        """Set preset timer values"""
        self.hours_var.set(str(hours))
        self.minutes_var.set(str(minutes))
        self.seconds_var.set(str(seconds))
    
    def get_timer_seconds(self):
        """Convert input values to total seconds"""
        try:
            hours = int(self.hours_var.get() or 0)
            minutes = int(self.minutes_var.get() or 0)
            seconds = int(self.seconds_var.get() or 0)
            return hours * 3600 + minutes * 60 + seconds
        except ValueError:
            return 0
    
    def format_time(self, seconds):
        """Format seconds as HH:MM:SS"""
        return str(timedelta(seconds=seconds))
    
    def start_timer(self):
        """Start or resume the timer"""
        if not self.timer_running:
            if not self.timer_paused:
                self.remaining_time = self.get_timer_seconds()
            
            if self.remaining_time > 0:
                self.timer_running = True
                self.timer_paused = False
                self.start_button.configure(text="RUNNING")
                self.timer_thread = threading.Thread(target=self.run_timer)
                self.timer_thread.daemon = True
                self.timer_thread.start()
    
    def pause_timer(self):
        """Pause or resume the timer"""
        if self.timer_running:
            self.timer_running = False
            self.timer_paused = True
            self.start_button.configure(text="RESUME")
        elif self.timer_paused:
            self.start_timer()
    
    def stop_timer(self):
        """Stop the timer and reset"""
        self.timer_running = False
        self.timer_paused = False
        self.remaining_time = 0
        self.start_button.configure(text="START")
        self.time_display.configure(text="00:00:00", foreground="#ffffff")
    
    def run_timer(self):
        """Main timer loop"""
        while self.timer_running and self.remaining_time > 0:
            self.root.after(0, self.update_display)
            time.sleep(1)
            self.remaining_time -= 1
        
        if self.remaining_time <= 0 and self.timer_running:
            self.timer_finished()
    
    def update_display(self):
        """Update the time display"""
        time_text = self.format_time(self.remaining_time)
        
        # Change color when time is running low (less than 1 minute)
        if self.remaining_time <= 60 and self.timer_running:
            self.time_display.configure(text=time_text, foreground="#ff6b6b")
        else:
            self.time_display.configure(text=time_text, foreground="#ffffff")
    
    def timer_finished(self):
        """Handle timer completion"""
        self.timer_running = False
        self.timer_paused = False
        self.start_button.configure(text="START")
        self.time_display.configure(text="00:00:00", foreground="#00ff00")
        
        # Flash the window
        self.flash_window()
        
        # Try to play notification sound
        try:
            self.play_notification_sound()
        except:
            pass  # Fail silently if sound doesn't work
    
    def flash_window(self):
        """Flash the window to get attention"""
        original_color = self.root.cget('bg')
        for _ in range(6):
            self.root.configure(bg="#ff6b6b")
            self.root.update()
            time.sleep(0.2)
            self.root.configure(bg=original_color)
            self.root.update()
            time.sleep(0.2)
    
    def play_notification_sound(self):
        """Play a simple notification sound"""
        # Generate a simple beep sound
        duration = 1000  # milliseconds
        freq = 800  # Hz
        
        # Create a simple sine wave
        sample_rate = 22050
        frames = int(duration * sample_rate / 1000)
        
        arr = []
        for i in range(frames):
            wave = 4096 * (i / frames) * (1 - i / frames)  # Triangle envelope
            wave *= 0.3  # Volume
            arr.append([int(wave * (1 + i / frames)), int(wave * (1 - i / frames))])
        
        sound = pygame.sndarray.make_sound(arr)
        sound.play()

def main():
    root = tk.Tk()
    app = TimerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
'''

# Save the main timer app file
with open('timer_app.py', 'w') as f:
    f.write(timer_app_code)

print("Created timer_app.py")