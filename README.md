# Minimalist Timer App

A sleek, dark-themed timer application built with Python and Tkinter, featuring cyan accents and a minimalist design.

## Features

🎨 **Sleek Dark UI** - Minimalist design with dark colors and cyan accents  
⏰ **Flexible Timer** - Set hours, minutes, and seconds  
⚡ **Quick Presets** - Common timer durations (1, 5, 10, 25, 30 minutes, 1 hour)  
⏯️ **Full Controls** - Start, pause, resume, and stop functionality  
🔔 **Visual & Audio Alerts** - Window flashing and sound notification when timer ends  
🚨 **Warning Colors** - Display turns red when under 1 minute remaining  
✅ **Completion Indicator** - Green display when timer finishes  

## Screenshots

The app features a clean, professional interface with:
- Large, easy-to-read time display
- Intuitive input fields for hours, minutes, and seconds
- Color-coded control buttons (green start, cyan pause, red stop)
- Quick preset buttons for common durations
- Visual feedback during countdown

## Installation & Setup

### Option 1: Full Version (with sound notification)

1. **Install Python** (3.7 or higher)
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the app**:
   ```bash
   python timer_app.py
   ```

### Option 2: Simple Version (no sound, no dependencies)

If you encounter issues with pygame or prefer no external dependencies:

1. **Install Python** (3.7 or higher) - that's it!
2. **Run the simple version**:
   ```bash
   python simple_timer_app.py
   ```

## Usage

### Setting a Timer
1. Enter the desired time using the Hours, Minutes, and Seconds fields
2. Click **START** to begin the countdown
3. The timer will display in large, clear numbers

### Quick Presets
Use the preset buttons for common timer durations:
- **1 min** - Quick break timer
- **5 min** - Short task timer  
- **10 min** - Medium task timer
- **25 min** - Pomodoro technique timer
- **30 min** - Extended focus session
- **1 hour** - Long work session

### Controls
- **START** - Begin countdown or resume from pause
- **PAUSE** - Pause the timer (button changes to RESUME)
- **STOP** - Stop and reset the timer

### Visual Feedback
- **White text** - Normal countdown
- **Red text** - Warning when less than 1 minute remains
- **Green text** - Timer completed
- **Window flash** - Visual alert when timer finishes

## Files Included

```
timer-app/
│
├── timer_app.py          # Main app with sound notifications
├── simple_timer_app.py   # Simple version without pygame
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Technical Details

### Built With
- **Python 3.7+** - Programming language
- **Tkinter** - GUI framework (built into Python)
- **Pygame** - Sound notifications (optional, only in full version)
- **Threading** - Non-blocking timer functionality

### Architecture
- Object-oriented design with clean separation of concerns
- Threading for timer countdown without blocking the UI
- Custom styling for consistent dark theme
- Error handling for invalid input values

### Color Scheme
- **Background**: `#1a1a1a` (Dark gray)
- **Primary accent**: `#00ffff` (Cyan)
- **Text**: `#ffffff` (White)
- **Warning**: `#ff6b6b` (Light red)
- **Success**: `#00ff00` (Green)
- **Buttons**: `#2d2d2d` (Medium gray)

## Troubleshooting

### Sound Issues
If you encounter problems with sound notifications:
- Use `simple_timer_app.py` instead
- Or install pygame properly: `pip install pygame`

### Import Errors
If you get module import errors:
- Ensure Python 3.7+ is installed
- For the simple version, only built-in modules are used
- For the full version, run: `pip install -r requirements.txt`

### Display Issues
- The app is designed for standard desktop resolutions
- Window is fixed size (400x500) and centers automatically
- Dark theme works best with dark desktop themes

## Customization

### Changing Colors
Edit the `setup_styles()` method in the timer app to modify colors:
```python
style.configure('Title.TLabel', 
               foreground='#your_color_here')
```

### Adding Presets
Modify the `presets` list in `create_widgets()`:
```python
presets = [("Custom", hours, minutes, seconds)]
```

### Window Size
Change the geometry in `__init__()`:
```python
self.root.geometry("width x height")
```

## License

This project is open source and available under the MIT License.

## Support

For issues or suggestions:
1. Check that you're using Python 3.7+
2. Try the simple version if having dependency issues
3. Ensure all files are in the same directory
4. Run from command line to see error messages

---

**Enjoy your productive timing sessions!** 🚀