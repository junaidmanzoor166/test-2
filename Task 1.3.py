import cv2
import numpy as np
from collections import deque
import tkinter as tk
from tkinter import filedialog
import os

# ============== FEATURE 1: IMAGE NEGATIVE ==============
def image_negative_window():
    """Feature 1: Image Negative from webcam"""
    window_name = "1: Image Negative"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 800, 400)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam not available!")
        cv2.putText(np.zeros((300, 600, 3), dtype=np.uint8), "Webcam not available!", 
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imshow(window_name, np.zeros((300, 600, 3), dtype=np.uint8))
        cv2.waitKey(2000)
        return
    
    print(f"Opening {window_name}")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Create negative image
        negative = 255 - frame
        
        # Create side-by-side view
        combined = np.hstack([frame, negative])
        
        # Add labels
        cv2.putText(combined, "Original", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(combined, "Negative", (frame.shape[1] + 10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(combined, "Press ESC to close", (250, combined.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imshow(window_name, combined)
        
        if cv2.waitKey(1) & 0xFF == 27:  # ESC
            break
    
    cap.release()
    cv2.destroyWindow(window_name)

# ============== FEATURE 2: VIDEO EFFECTS (WITH MORE EFFECTS) ==============
def video_effects_window():
    """Feature 2: Real-time Video Effects with 12 effects"""
    window_name = "2: Video Effects"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 800, 400)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam not available!")
        cv2.putText(np.zeros((300, 600, 3), dtype=np.uint8), "Webcam not available!", 
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imshow(window_name, np.zeros((300, 600, 3), dtype=np.uint8))
        cv2.waitKey(2000)
        return
    
    effects = ['Original', 'Grayscale', 'Sepia', 'Sketch', 'Edges', 'Blur', 
               'Invert', 'Thermal', 'Pencil Sketch', 'Oil Painting', 
               'Stylization', 'Detail Enhancement']
    current_effect = 0
    
    print(f"Opening {window_name}")
    print("Press 1-9,0,-,= to change effects (12 effects total), ESC to exit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Apply effect based on current selection
        if current_effect == 0:  # Original
            processed = frame.copy()
        elif current_effect == 1:  # Grayscale
            processed = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            processed = cv2.cvtColor(processed, cv2.COLOR_GRAY2BGR)
        elif current_effect == 2:  # Sepia
            kernel = np.array([[0.272, 0.534, 0.131],
                              [0.349, 0.686, 0.168],
                              [0.393, 0.769, 0.189]])
            processed = cv2.transform(frame, kernel)
            processed = np.clip(processed, 0, 255)
        elif current_effect == 3:  # Sketch
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            inverted = 255 - gray
            blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
            sketch = cv2.divide(gray, 255 - blurred, scale=256)
            processed = cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)
        elif current_effect == 4:  # Edges
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray, 50, 150)
            processed = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        elif current_effect == 5:  # Blur
            processed = cv2.GaussianBlur(frame, (15, 15), 0)
        elif current_effect == 6:  # Invert
            processed = 255 - frame
        elif current_effect == 7:  # Thermal
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            processed = cv2.applyColorMap(gray, cv2.COLORMAP_JET)
        elif current_effect == 8:  # Pencil Sketch
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            # Invert the grayscale image
            inverted = 255 - gray
            # Apply Gaussian blur
            blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
            # Blend the original and blurred image
            processed = cv2.divide(gray, 255 - blurred, scale=256)
            processed = cv2.cvtColor(processed, cv2.COLOR_GRAY2BGR)
        elif current_effect == 9:  # Oil Painting
            processed = cv2.xphoto.oilPainting(frame, 7, 1)
        elif current_effect == 10:  # Stylization
            processed = cv2.stylization(frame, sigma_s=60, sigma_r=0.6)
        elif current_effect == 11:  # Detail Enhancement
            processed = cv2.detailEnhance(frame, sigma_s=10, sigma_r=0.15)
        
        # Create side-by-side view
        combined = np.hstack([frame, processed])
        
        # Add effect name and instructions
        effect_text = f"Effect: {effects[current_effect]}"
        cv2.putText(combined, effect_text, (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(combined, "Press 1-9,0,-,= to change effects (12 effects)", 
                   (10, combined.shape[0] - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(combined, "Press ESC to close", 
                   (10, combined.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        cv2.imshow(window_name, combined)
        
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
        elif key == ord('1'):
            current_effect = 0
        elif key == ord('2'):
            current_effect = 1
        elif key == ord('3'):
            current_effect = 2
        elif key == ord('4'):
            current_effect = 3
        elif key == ord('5'):
            current_effect = 4
        elif key == ord('6'):
            current_effect = 5
        elif key == ord('7'):
            current_effect = 6
        elif key == ord('8'):
            current_effect = 7
        elif key == ord('9'):
            current_effect = 8
        elif key == ord('0'):
            current_effect = 9
        elif key == ord('-'):
            current_effect = 10
        elif key == ord('='):
            current_effect = 11
    
    cap.release()
    cv2.destroyWindow(window_name)

# ============== FEATURE 3: MOTION DETECTOR ==============
def motion_detector_window():
    """Feature 3: Motion Detector"""
    window_name = "3: Motion Detector"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 800, 300)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam not available!")
        cv2.putText(np.zeros((300, 600, 3), dtype=np.uint8), "Webcam not available!", 
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imshow(window_name, np.zeros((300, 600, 3), dtype=np.uint8))
        cv2.waitKey(2000)
        return
    
    # Initialize background subtractor
    fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=True)
    
    print(f"Opening {window_name}")
    print("Move in front of camera to detect motion")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Apply background subtraction
        fgmask = fgbg.apply(frame)
        
        # Remove shadows and noise
        _, fgmask = cv2.threshold(fgmask, 250, 255, cv2.THRESH_BINARY)
        kernel = np.ones((5, 5), np.uint8)
        fgmask = cv2.morphologyEx(fgmask, cv2.MORPH_OPEN, kernel)
        fgmask = cv2.morphologyEx(fgmask, cv2.MORPH_CLOSE, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(fgmask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Draw bounding boxes around moving objects
        motion_frame = frame.copy()
        motion_count = 0
        
        for contour in contours:
            if cv2.contourArea(contour) > 500:  # Minimum area threshold
                motion_count += 1
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(motion_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(motion_frame, "MOTION", (x, y - 10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # Convert mask to BGR for display
        fgmask_bgr = cv2.cvtColor(fgmask, cv2.COLOR_GRAY2BGR)
        
        # Create combined view
        top_row = np.hstack([frame, motion_frame])
        bottom_row = np.hstack([fgmask_bgr, np.zeros_like(fgmask_bgr)])
        combined = np.vstack([top_row, bottom_row])
        
        # Add labels
        cv2.putText(combined, "Original", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(combined, "Motion Detection", (frame.shape[1] + 10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(combined, "Motion Mask", (10, frame.shape[0] + 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Add motion status
        status = f"Motion Objects: {motion_count}"
        cv2.putText(combined, status, (frame.shape[1] + 10, frame.shape[0] + 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0) if motion_count > 0 else (0, 0, 255), 2)
        
        cv2.putText(combined, "Press ESC to close", (300, combined.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        cv2.imshow(window_name, combined)
        
        if cv2.waitKey(1) & 0xFF == 27:
            break
    
    cap.release()
    cv2.destroyWindow(window_name)

# ============== FEATURE 4: FACE DETECTION (IMPROVED) ==============
def face_detection_window():
    """Feature 4: Face Detection with Eye and Smile Detection"""
    window_name = "4: Face Detection"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 800, 400)
    
    # Load pre-trained classifiers
    try:
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
        
        if face_cascade.empty() or eye_cascade.empty() or smile_cascade.empty():
            print("Some classifiers not loaded!")
            return
    except:
        print("Error loading classifiers!")
        return
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam not available!")
        cv2.putText(np.zeros((300, 600, 3), dtype=np.uint8), "Webcam not available!", 
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imshow(window_name, np.zeros((300, 600, 3), dtype=np.uint8))
        cv2.waitKey(2000)
        return
    
    print(f"Opening {window_name}")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Convert to grayscale for detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5, minSize=(30, 30))
        
        # Draw rectangles around faces and detect eyes/smiles
        face_frame = frame.copy()
        face_count = 0
        eye_count = 0
        smile_count = 0
        
        for (x, y, w, h) in faces:
            face_count += 1
            # Draw rectangle around face
            cv2.rectangle(face_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(face_frame, "Face", (x, y - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            # Region of Interest for eyes
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = face_frame[y:y+h, x:x+w]
            
            # Detect eyes
            eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=5)
            for (ex, ey, ew, eh) in eyes:
                eye_count += 1
                cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (255, 0, 0), 2)
                cv2.putText(roi_color, "Eye", (ex, ey - 5), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 0, 0), 1)
            
            # Detect smile in lower half of face
            roi_gray_smile = gray[y + h//2:y + h, x:x + w]
            smiles = smile_cascade.detectMultiScale(roi_gray_smile, scaleFactor=1.8, minNeighbors=20)
            for (sx, sy, sw, sh) in smiles:
                smile_count += 1
                cv2.rectangle(roi_color, (sx, sy + h//2), (sx + sw, sy + sh + h//2), (0, 0, 255), 2)
                cv2.putText(roi_color, "Smile", (sx, sy + h//2 - 5), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
        
        # Create side-by-side view
        combined = np.hstack([frame, face_frame])
        
        # Add detection counts and instructions
        cv2.putText(combined, f"Faces: {face_count} | Eyes: {eye_count} | Smiles: {smile_count}", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.putText(combined, "Press ESC to close", (10, combined.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imshow(window_name, combined)
        
        if cv2.waitKey(1) & 0xFF == 27:
            break
    
    cap.release()
    cv2.destroyWindow(window_name)

# ============== FEATURE 5: IMPROVED COLOR DETECTION ==============
def color_detection_window():
    """Feature 5: IMPROVED Color Detection with better interface"""
    window_name = "5: Color Detection"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 900, 500)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam not available!")
        cv2.putText(np.zeros((300, 600, 3), dtype=np.uint8), "Webcam not available!", 
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imshow(window_name, np.zeros((300, 600, 3), dtype=np.uint8))
        cv2.waitKey(2000)
        return
    
    # Define improved color ranges (in HSV)
    color_ranges = {
        'Red': [([0, 150, 100], [10, 255, 255]), ([170, 150, 100], [180, 255, 255])],
        'Green': [([40, 50, 50], [80, 255, 255])],
        'Blue': [([100, 150, 50], [130, 255, 255])],
        'Yellow': [([20, 100, 100], [35, 255, 255])],
        'Orange': [([10, 150, 100], [20, 255, 255])],
        'Purple': [([130, 50, 50], [160, 255, 255])]
    }
    
    # Color display values (BGR)
    color_display = {
        'Red': (0, 0, 255),
        'Green': (0, 255, 0),
        'Blue': (255, 0, 0),
        'Yellow': (0, 255, 255),
        'Orange': (0, 165, 255),
        'Purple': (255, 0, 127)
    }
    
    current_color = 'Red'
    detection_threshold = 500  # Minimum area for detection
    
    print(f"Opening {window_name}")
    print("Press r,g,b,y,o,p to select color, +/- to adjust threshold, ESC to exit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Flip frame horizontally for mirror effect
        frame = cv2.flip(frame, 1)
        
        # Convert to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Create mask for current color
        mask = np.zeros((frame.shape[0], frame.shape[1]), dtype=np.uint8)
        
        # Handle multiple ranges for colors like Red
        for lower_upper in color_ranges[current_color]:
            lower = np.array(lower_upper[0])
            upper = np.array(lower_upper[1])
            color_mask = cv2.inRange(hsv, lower, upper)
            mask = cv2.bitwise_or(mask, color_mask)
        
        # Remove noise with better morphological operations
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        mask = cv2.dilate(mask, kernel, iterations=1)
        
        # Find contours
        contours, _ = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Draw detected objects with enhanced visualization
        result = frame.copy()
        object_count = 0
        total_area = 0
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > detection_threshold:
                object_count += 1
                total_area += area
                x, y, w, h = cv2.boundingRect(contour)
                
                # Draw bounding box with gradient color
                color = color_display[current_color]
                cv2.rectangle(result, (x, y), (x + w, y + h), color, 3)
                cv2.putText(result, current_color, (x, y - 10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
                
                # Draw center point
                center_x = x + w // 2
                center_y = y + h // 2
                cv2.circle(result, (center_x, center_y), 5, (255, 255, 255), -1)
                
                # Add area text
                cv2.putText(result, f"Area: {int(area)}", (x, y + h + 20), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        
        # Convert mask to BGR for display
        mask_bgr = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
        
        # Create color palette sidebar
        palette_width = 100
        palette = np.zeros((frame.shape[0], palette_width, 3), dtype=np.uint8)
        
        colors_list = list(color_ranges.keys())
        section_height = frame.shape[0] // len(colors_list)
        
        for i, color_name in enumerate(colors_list):
            y_start = i * section_height
            y_end = (i + 1) * section_height
            
            # Fill section with color
            palette[y_start:y_end, :] = color_display[color_name]
            
            # Highlight current color
            if color_name == current_color:
                cv2.rectangle(palette, (0, y_start), (palette_width, y_end), (255, 255, 255), 3)
            
            # Add color name
            cv2.putText(palette, color_name, (5, y_start + 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # Create combined view
        left_panel = np.hstack([frame, result])
        right_panel = np.hstack([mask_bgr, palette])
        combined = np.hstack([left_panel, right_panel])
        
        # Add labels
        labels = ["Original", f"{current_color} Detection", "Color Mask", "Color Palette"]
        positions = [(10, 30), (frame.shape[1] + 10, 30), 
                    (2*frame.shape[1] + 10, 30), (3*frame.shape[1] + 10, 30)]
        
        for label, (x, y) in zip(labels, positions):
            cv2.putText(combined, label, (x, y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Add statistics and instructions
        stats_y = combined.shape[0] - 80
        cv2.putText(combined, f"Detecting: {current_color}", (10, stats_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, color_display[current_color], 2)
        cv2.putText(combined, f"Objects: {object_count} | Total Area: {int(total_area)}", 
                   (10, stats_y + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 1)
        cv2.putText(combined, f"Threshold: {detection_threshold} (+/- to adjust)", 
                   (10, stats_y + 50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 1)
        cv2.putText(combined, "Keys: r,g,b,y,o,p = colors | +/- = threshold | ESC = exit", 
                   (10, combined.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        cv2.imshow(window_name, combined)
        
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
        elif key == ord('r'):
            current_color = 'Red'
        elif key == ord('g'):
            current_color = 'Green'
        elif key == ord('b'):
            current_color = 'Blue'
        elif key == ord('y'):
            current_color = 'Yellow'
        elif key == ord('o'):
            current_color = 'Orange'
        elif key == ord('p'):
            current_color = 'Purple'
        elif key == ord('+') or key == ord('='):
            detection_threshold += 50
        elif key == ord('-'):
            detection_threshold = max(50, detection_threshold - 50)
    
    cap.release()
    cv2.destroyWindow(window_name)

# ============== FEATURE 6: IMPROVED DRAWING ON WEBCAM ==============
class ImprovedWebcamDrawing:
    """Improved Drawing on webcam feed with cleaner interface"""
    def __init__(self):
        self.window_name = "6: Drawing on Webcam"
        cv2.namedWindow(self.window_name, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(self.window_name, 900, 600)
        
        # Initialize webcam
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            print("Webcam not available!")
            return
        
        # Create drawing canvas (transparent overlay)
        self.canvas = None
        
        # Drawing variables
        self.drawing = False
        self.last_point = None
        self.current_color = (0, 0, 255)  # Red
        self.brush_size = 5
        self.shapes = ['freehand', 'line', 'rectangle', 'circle', 'ellipse']
        self.current_shape = 'freehand'
        self.start_point = None
        
        # Color palette with more colors
        self.colors = [
            ((0, 0, 255), "Red"),
            ((0, 255, 0), "Green"),
            ((255, 0, 0), "Blue"),
            ((0, 255, 255), "Yellow"),
            ((255, 0, 255), "Magenta"),
            ((255, 255, 0), "Cyan"),
            ((0, 0, 0), "Black"),
            ((255, 255, 255), "White"),
            ((128, 128, 128), "Gray"),
            ((0, 128, 128), "Teal")
        ]
        
        # Drawing history for undo
        self.history = []
        self.max_history = 10
        
        print(f"Opening {self.window_name}")
        print("Controls:")
        print("  Left click & drag: Draw")
        print("  Right click: Change shape")
        print("  Mouse wheel: Change brush size")
        print("  u: Undo last drawing")
        print("  c: Clear all")
        print("  s: Save screenshot")
        print("  ESC: Exit")
        
        # Set mouse callback
        cv2.setMouseCallback(self.window_name, self.mouse_callback)
    
    def draw_sidebar(self, frame):
        """Draw clean sidebar with controls"""
        h, w = frame.shape[:2]
        sidebar_width = 200
        
        # Create sidebar background
        sidebar = np.zeros((h, sidebar_width, 3), dtype=np.uint8)
        sidebar[:] = (50, 50, 70)
        
        # Draw title
        cv2.putText(sidebar, "DRAWING", (20, 40), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        cv2.putText(sidebar, "CONTROLS", (20, 70), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        
        # Draw color palette
        cv2.putText(sidebar, "Colors:", (10, 110), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        color_size = 25
        for i, (color, name) in enumerate(self.colors):
            row = i // 2
            col = i % 2
            x = 10 + col * (color_size + 60)
            y = 130 + row * (color_size + 10)
            
            # Draw color button
            cv2.rectangle(sidebar, (x, y), (x + color_size, y + color_size), color, -1)
            
            # Highlight current color
            if color == self.current_color:
                cv2.rectangle(sidebar, (x-2, y-2), (x + color_size + 2, y + color_size + 2), 
                             (255, 255, 255), 2)
            
            # Add color name
            cv2.putText(sidebar, name, (x + color_size + 5, y + color_size - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        
        # Draw shape selector
        cv2.putText(sidebar, "Shapes:", (10, 230), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        shape_start_y = 250
        for i, shape in enumerate(self.shapes):
            y = shape_start_y + i * 30
            color = (255, 0, 0) if shape == self.current_shape else (150, 150, 150)
            cv2.putText(sidebar, f"{i+1}. {shape}", (20, y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
        
        # Draw brush size indicator
        cv2.putText(sidebar, f"Brush Size: {self.brush_size}", (10, 430), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.circle(sidebar, (60, 460), min(self.brush_size, 20), self.current_color, -1)
        cv2.circle(sidebar, (60, 460), min(self.brush_size, 20), (255, 255, 255), 1)
        
        # Draw current settings
        cv2.putText(sidebar, f"Current: {self.current_shape}", (10, 500), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
        
        current_color_name = [name for color, name in self.colors if color == self.current_color][0]
        cv2.putText(sidebar, f"Color: {current_color_name}", (10, 520), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.current_color, 1)
        
        # Draw key controls
        cv2.putText(sidebar, "Keys:", (10, 550), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        controls = [
            "u: Undo",
            "c: Clear",
            "s: Save",
            "ESC: Exit"
        ]
        for i, control in enumerate(controls):
            cv2.putText(sidebar, control, (20, 570 + i * 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
        
        return sidebar
    
    def mouse_callback(self, event, x, y, flags, param):
        """Handle mouse events"""
        # Ignore clicks in sidebar area (right 200 pixels)
        if x > 700:  # Webcam area is 700px wide
            # Check if click is in color palette area
            sidebar_x = x - 700  # Convert to sidebar coordinates
            
            # Check color buttons
            color_size = 25
            for i, (color, name) in enumerate(self.colors):
                row = i // 2
                col = i % 2
                btn_x = 10 + col * (color_size + 60)
                btn_y = 130 + row * (color_size + 10)
                
                if (btn_x <= sidebar_x <= btn_x + color_size and 
                    btn_y <= y <= btn_y + color_size):
                    self.current_color = color
                    return
            
            return
        
        # Handle drawing events in webcam area
        if event == cv2.EVENT_LBUTTONDOWN:
            self.drawing = True
            self.last_point = (x, y)
            self.start_point = (x, y)
            
            # Save current canvas to history
            if self.canvas is not None:
                self.history.append(self.canvas.copy())
                if len(self.history) > self.max_history:
                    self.history.pop(0)
                
        elif event == cv2.EVENT_MOUSEMOVE:
            if self.drawing:
                # Initialize canvas if needed
                if self.canvas is None:
                    ret, frame = self.cap.read()
                    if ret:
                        self.canvas = np.zeros_like(frame)
                
                if self.current_shape == 'freehand':
                    cv2.line(self.canvas, self.last_point, (x, y), self.current_color, self.brush_size)
                    self.last_point = (x, y)
                    
        elif event == cv2.EVENT_LBUTTONUP:
            if self.drawing:
                # Initialize canvas if needed
                if self.canvas is None:
                    ret, frame = self.cap.read()
                    if ret:
                        self.canvas = np.zeros_like(frame)
                
                # Finalize shape
                if self.current_shape == 'line':
                    cv2.line(self.canvas, self.start_point, (x, y), self.current_color, self.brush_size)
                elif self.current_shape == 'rectangle':
                    cv2.rectangle(self.canvas, self.start_point, (x, y), self.current_color, self.brush_size)
                elif self.current_shape == 'circle':
                    radius = int(np.sqrt((x - self.start_point[0])**2 + (y - self.start_point[1])**2))
                    cv2.circle(self.canvas, self.start_point, radius, self.current_color, self.brush_size)
                elif self.current_shape == 'ellipse':
                    center_x = (self.start_point[0] + x) // 2
                    center_y = (self.start_point[1] + y) // 2
                    axis_x = abs(x - self.start_point[0]) // 2
                    axis_y = abs(y - self.start_point[1]) // 2
                    cv2.ellipse(self.canvas, (center_x, center_y), (axis_x, axis_y), 
                               0, 0, 360, self.current_color, self.brush_size)
                
                self.drawing = False
        
        elif event == cv2.EVENT_RBUTTONDOWN:
            # Cycle through shapes
            current_index = self.shapes.index(self.current_shape)
            self.current_shape = self.shapes[(current_index + 1) % len(self.shapes)]
        
        elif event == cv2.EVENT_MOUSEWHEEL:
            # Change brush size
            if flags > 0:  # Scroll up
                self.brush_size = min(self.brush_size + 1, 30)
            else:  # Scroll down
                self.brush_size = max(self.brush_size - 1, 1)
    
    def run(self):
        """Run the improved webcam drawing window"""
        if not self.cap.isOpened():
            print("Failed to open webcam!")
            return
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Resize frame to fit in 700px width
            frame = cv2.resize(frame, (700, 600))
            
            # Initialize canvas if needed
            if self.canvas is None:
                self.canvas = np.zeros_like(frame)
            else:
                # Resize canvas to match frame
                self.canvas = cv2.resize(self.canvas, (700, 600))
            
            # Blend webcam frame with drawing canvas
            if self.canvas is not None:
                # Create mask from drawing (where drawing is not black)
                mask = cv2.cvtColor(self.canvas, cv2.COLOR_BGR2GRAY)
                _, mask = cv2.threshold(mask, 1, 255, cv2.THRESH_BINARY)
                
                # Invert mask
                mask_inv = cv2.bitwise_not(mask)
                
                # Extract drawing and background
                drawing_part = cv2.bitwise_and(self.canvas, self.canvas, mask=mask)
                background_part = cv2.bitwise_and(frame, frame, mask=mask_inv)
                
                # Combine
                frame = cv2.add(background_part, drawing_part)
            
            # Draw sidebar
            sidebar = self.draw_sidebar(frame)
            
            # Combine webcam feed with sidebar
            combined = np.hstack([frame, sidebar])
            
            # Add instructions at bottom of webcam area
            cv2.putText(combined, "Draw on the left side | Controls on the right", 
                       (10, 590), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            cv2.imshow(self.window_name, combined)
            
            key = cv2.waitKey(1) & 0xFF
            if key == 27:  # ESC
                break
            elif key == ord('c'):  # Clear
                if self.canvas is not None:
                    self.canvas = np.zeros_like(self.canvas)
                    self.history = []
            elif key == ord('s'):  # Save
                if self.canvas is not None:
                    # Save the combined image
                    cv2.imwrite('webcam_drawing_improved.png', combined)
                    print("Drawing saved as 'webcam_drawing_improved.png'")
            elif key == ord('u'):  # Undo
                if self.history:
                    self.canvas = self.history.pop()
            elif ord('1') <= key <= ord('5'):  # Shape selection 1-5
                index = key - ord('1')
                if index < len(self.shapes):
                    self.current_shape = self.shapes[index]
        
        self.cap.release()
        cv2.destroyWindow(self.window_name)

def improved_webcam_drawing_window():
    """Wrapper function for Improved Webcam Drawing"""
    canvas_app = ImprovedWebcamDrawing()
    canvas_app.run()

# ============== FEATURE 7: FIXED OBJECT TRACKER ==============
def fixed_object_tracker_window():
    """Feature 7: FIXED Object Tracker with Static Background"""
    window_name = "7: Object Tracker"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 1000, 500)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam not available!")
        cv2.putText(np.zeros((300, 600, 3), dtype=np.uint8), "Webcam not available!", 
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imshow(window_name, np.zeros((300, 600, 3), dtype=np.uint8))
        cv2.waitKey(2000)
        return
    
    # Background variables
    background = None
    background_captured = False
    
    print(f"Opening {window_name}")
    print("Instructions:")
    print("1. Press 'c' to capture background (step out of frame)")
    print("2. Step back into frame to see object tracking")
    print("3. Press 'r' to reset background")
    print("4. Press ESC to exit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Flip frame for mirror effect
        frame = cv2.flip(frame, 1)
        
        # If background is captured, perform object tracking
        if background_captured and background is not None:
            # Convert current frame to grayscale
            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray_frame = cv2.GaussianBlur(gray_frame, (21, 21), 0)
            
            # Compute absolute difference between current frame and background
            frame_diff = cv2.absdiff(background, gray_frame)
            
            # Apply threshold to get binary mask
            _, thresh = cv2.threshold(frame_diff, 25, 255, cv2.THRESH_BINARY)
            
            # Apply dilation to fill gaps in detected objects
            thresh = cv2.dilate(thresh, None, iterations=2)
            
            # Find contours of moving objects
            contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, 
                                          cv2.CHAIN_APPROX_SIMPLE)
            
            # Create output frame
            output_frame = frame.copy()
            object_count = 0
            
            for contour in contours:
                area = cv2.contourArea(contour)
                
                # Filter small objects (adjust threshold as needed)
                if area > 500:  # Minimum area threshold
                    object_count += 1
                    x, y, w, h = cv2.boundingRect(contour)
                    
                    # Draw bounding box around detected object
                    cv2.rectangle(output_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.putText(output_frame, f"Object {object_count}", (x, y - 10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                    
                    # Draw center point
                    center_x = x + w // 2
                    center_y = y + h // 2
                    cv2.circle(output_frame, (center_x, center_y), 5, (0, 0, 255), -1)
            
            # Add status text
            status_text = f"Objects Tracked: {object_count}"
            cv2.putText(output_frame, status_text, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Convert threshold to BGR for display
            thresh_bgr = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)
            
        else:
            # No background captured yet
            output_frame = frame.copy()
            thresh_bgr = np.zeros_like(frame)
            
            # Show instructions
            cv2.putText(output_frame, "Press 'c' to capture background", (50, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
            cv2.putText(output_frame, "Step OUT of frame before capturing", (50, 100), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        
        # Create side-by-side views
        if background_captured and background is not None:
            # Convert background to color for display
            background_display = cv2.cvtColor(background, cv2.COLOR_GRAY2BGR) if len(background.shape) == 2 else background
            
            # Create 2x2 grid
            top_row = np.hstack([frame, output_frame])
            bottom_row = np.hstack([background_display, thresh_bgr])
            combined = np.vstack([top_row, bottom_row])
            
            # Add labels
            cv2.putText(combined, "Original", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(combined, "Object Tracking", (frame.shape[1] + 10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(combined, "Captured Background", (10, frame.shape[0] + 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(combined, "Motion Mask", (frame.shape[1] + 10, frame.shape[0] + 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        else:
            # Show only original frame with instructions
            combined = frame.copy()
            cv2.putText(combined, "OBJECT TRACKER - READY", (50, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
            cv2.putText(combined, "Press 'c' to capture background (step out of frame first)", 
                       (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Add instructions at bottom
        cv2.putText(combined, "Press 'c': Capture Background | 'r': Reset | ESC: Exit", 
                   (10, combined.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        cv2.imshow(window_name, combined)
        
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
        elif key == ord('c'):  # Capture background
            # Convert to grayscale and blur
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            background = cv2.GaussianBlur(gray, (21, 21), 0)
            background_captured = True
            print("Background captured!")
        elif key == ord('r'):  # Reset background
            background = None
            background_captured = False
            print("Background reset. Press 'c' to capture new background.")
    
    cap.release()
    cv2.destroyWindow(window_name)

# ============== FEATURE 8: FIXED BACKGROUND REMOVER ==============
def fixed_background_remover_window():
    """Feature 8: Fixed Background Remover - Only changes background, keeps you visible"""
    window_name = "8: Background Remover (Green Screen Style)"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 900, 500)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam not available!")
        cv2.putText(np.zeros((300, 600, 3), dtype=np.uint8), "Webcam not available!", 
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imshow(window_name, np.zeros((300, 600, 3), dtype=np.uint8))
        cv2.waitKey(2000)
        return
    
    # Background options
    backgrounds = [
        'Original', 
        'Blur', 
        'Black', 
        'White', 
        'Green Screen',
        'Blue Gradient',
        'Sunset',
        'Space',
        'Beach',
        'Forest'
    ]
    
    current_bg = 0
    
    # Store the first frame as initial background
    ret, initial_frame = cap.read()
    if not ret:
        return
    
    # Flip for mirror effect
    initial_frame = cv2.flip(initial_frame, 1)
    static_background = initial_frame.copy()
    
    print(f"Opening {window_name}")
    print("This uses a STATIC background capture method.")
    print("Stand in front of camera, then press 'c' to capture background WITHOUT you.")
    print("Then step back into frame to see the effect!")
    print("Press 1-0 to change background, ESC to exit")
    
    background_captured = False
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Flip for mirror effect
        frame = cv2.flip(frame, 1)
        
        if not background_captured:
            # Show instructions for capturing background
            instruction_frame = frame.copy()
            cv2.putText(instruction_frame, "Step OUT of frame and press 'c' to capture background", 
                       (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            cv2.putText(instruction_frame, "Then step BACK into frame to see background replacement", 
                       (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            cv2.putText(instruction_frame, "Press 'c' to capture background | ESC to cancel", 
                       (50, frame.shape[0] - 50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
            
            cv2.imshow(window_name, instruction_frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('c'):
                static_background = frame.copy()
                background_captured = True
                print("Background captured! Now step into frame.")
                continue
            elif key == 27:
                break
            continue
        
        # Once background is captured, apply background replacement
        # Create foreground mask by comparing current frame with static background
        diff = cv2.absdiff(frame, static_background)
        diff_gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        
        # Apply threshold to get mask
        _, mask = cv2.threshold(diff_gray, 30, 255, cv2.THRESH_BINARY)
        
        # Apply morphological operations to clean up mask
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        mask = cv2.dilate(mask, kernel, iterations=2)
        
        # Apply Gaussian blur to smooth edges
        mask = cv2.GaussianBlur(mask, (5, 5), 0)
        
        # Create inverse mask for background
        mask_inv = cv2.bitwise_not(mask)
        
        # Prepare selected background
        h, w = frame.shape[:2]
        
        if current_bg == 0:  # Original
            background = static_background.copy()
        elif current_bg == 1:  # Blur
            background = cv2.GaussianBlur(static_background, (51, 51), 0)
        elif current_bg == 2:  # Black
            background = np.zeros((h, w, 3), dtype=np.uint8)
        elif current_bg == 3:  # White
            background = np.ones((h, w, 3), dtype=np.uint8) * 255
        elif current_bg == 4:  # Green Screen
            background = np.zeros((h, w, 3), dtype=np.uint8)
            background[:] = (0, 255, 0)
        elif current_bg == 5:  # Blue Gradient
            gradient = np.zeros((h, w, 3), dtype=np.uint8)
            for i in range(h):
                blue_intensity = int(255 * i / h)
                gradient[i, :] = (blue_intensity, blue_intensity//2, 255 - blue_intensity//2)
            background = gradient
        elif current_bg == 6:  # Sunset
            sunset = np.zeros((h, w, 3), dtype=np.uint8)
            for i in range(h):
                # Orange to purple gradient
                r = int(255 * (h - i) / h)
                g = int(100 * (h - i) / h)
                b = int(200 * i / h)
                sunset[i, :] = (b, g, r)
            background = sunset
        elif current_bg == 7:  # Space
            space = np.zeros((h, w, 3), dtype=np.uint8)
            space[:] = (10, 10, 30)  # Dark blue
            # Add stars
            for _ in range(100):
                x = np.random.randint(0, w)
                y = np.random.randint(0, h)
                size = np.random.randint(1, 3)
                brightness = np.random.randint(200, 255)
                cv2.circle(space, (x, y), size, (brightness, brightness, brightness), -1)
            background = space
        elif current_bg == 8:  # Beach (simplified)
            beach = np.zeros((h, w, 3), dtype=np.uint8)
            # Sky (top 60%)
            beach[0:int(h*0.6), :] = (255, 200, 100)  # Light blue sky
            # Sea (middle 20%)
            beach[int(h*0.6):int(h*0.8), :] = (200, 150, 50)  # Blue sea
            # Sand (bottom 20%)
            beach[int(h*0.8):, :] = (100, 200, 255)  # Yellow sand
            background = beach
        elif current_bg == 9:  # Forest
            forest = np.zeros((h, w, 3), dtype=np.uint8)
            # Green gradient
            for i in range(h):
                green_intensity = int(100 + 155 * i / h)
                forest[i, :] = (0, green_intensity, 0)
            background = forest
        
        # Extract foreground (you) using mask
        foreground = cv2.bitwise_and(frame, frame, mask=mask)
        
        # Extract background using inverse mask
        background_part = cv2.bitwise_and(background, background, mask=mask_inv)
        
        # Combine foreground and background
        result = cv2.add(foreground, background_part)
        
        # Create mask visualization
        mask_visual = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
        
        # Create combined view
        top_row = np.hstack([frame, result])
        bottom_row = np.hstack([mask_visual, background])
        combined = np.vstack([top_row, bottom_row])
        
        # Add labels
        cv2.putText(combined, "Original (You + Background)", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(combined, f"Result: {backgrounds[current_bg]}", 
                   (w + 10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(combined, "Foreground Mask (White=You)", (10, h + 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(combined, "Selected Background", (w + 10, h + 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Add instructions
        bg_keys = "1:Orig 2:Blur 3:Black 4:White 5:Green 6:Gradient 7:Sunset 8:Space 9:Beach 0:Forest"
        cv2.putText(combined, bg_keys, 
                   (10, combined.shape[0] - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        cv2.putText(combined, "Press 1-0 to change background | ESC to exit", 
                   (10, combined.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        cv2.imshow(window_name, combined)
        
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
        elif ord('1') <= key <= ord('9'):
            current_bg = key - ord('1')
        elif key == ord('0'):
            current_bg = 9
        elif key == ord('c'):  # Re-capture background
            static_background = frame.copy()
            print("Background re-captured!")
    
    cap.release()
    cv2.destroyWindow(window_name)

# ============== FILE DIALOG HELPER ==============
def select_files(title="Select files", filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")]):
    """Open file dialog to select multiple images"""
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    files = filedialog.askopenfilenames(title=title, filetypes=filetypes)
    root.destroy()
    return list(files)

def select_file(title="Select file", filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")]):
    """Open file dialog to select a single image"""
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    file = filedialog.askopenfilename(title=title, filetypes=filetypes)
    root.destroy()
    return file

# ============== FEATURE 9: FEATURE DETECTION & MATCHING WITH FILE UPLOAD ==============
def feature_detection_matching_window():
    """Feature 9: Feature Detection and Matching with file upload"""
    window_name = "9: Feature Detection & Matching"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 1200, 800)
    
    print("\n" + "="*60)
    print("FEATURE DETECTION & MATCHING")
    print("="*60)
    print("Please select two images for feature detection and matching...")
    
    # Ask user to select two images
    files = select_files("Select two images for feature matching", 
                         [("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.JPG *.JPEG *.PNG")])
    
    if len(files) < 2:
        print("Please select at least two images!")
        # Create sample images if user cancels
        img_size = 400
        img1 = np.zeros((img_size, img_size, 3), dtype=np.uint8)
        img2 = np.zeros((img_size, img_size, 3), dtype=np.uint8)
        
        cv2.circle(img1, (200, 200), 80, (0, 255, 0), -1)
        cv2.rectangle(img1, (100, 100), (150, 150), (255, 0, 0), -1)
        cv2.putText(img1, "Sample A", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        cv2.circle(img2, (220, 180), 70, (0, 200, 0), -1)
        cv2.rectangle(img2, (120, 80), (170, 130), (200, 0, 0), -1)
        cv2.putText(img2, "Sample B", (60, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        print("Using sample images instead.")
    else:
        # Load selected images
        img1 = cv2.imread(files[0])
        img2 = cv2.imread(files[1])
        
        if img1 is None or img2 is None:
            print("Error loading images! Using sample images instead.")
            img_size = 400
            img1 = np.zeros((img_size, img_size, 3), dtype=np.uint8)
            img2 = np.zeros((img_size, img_size, 3), dtype=np.uint8)
            
            cv2.circle(img1, (200, 200), 80, (0, 255, 0), -1)
            cv2.rectangle(img1, (100, 100), (150, 150), (255, 0, 0), -1)
            cv2.putText(img1, "Sample A", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            
            cv2.circle(img2, (220, 180), 70, (0, 200, 0), -1)
            cv2.rectangle(img2, (120, 80), (170, 130), (200, 0, 0), -1)
            cv2.putText(img2, "Sample B", (60, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        else:
            # Resize images to have same height for better display
            height = min(img1.shape[0], img2.shape[0], 500)
            width1 = int(img1.shape[1] * height / img1.shape[0])
            width2 = int(img2.shape[1] * height / img2.shape[0])
            
            img1 = cv2.resize(img1, (width1, height))
            img2 = cv2.resize(img2, (width2, height))
            print(f"Loaded: {os.path.basename(files[0])} and {os.path.basename(files[1])}")
    
    algorithms = ['ORB', 'SIFT', 'BRISK', 'AKAZE']
    current_algorithm = 0
    
    print("\nPress 1-4 to switch algorithms:")
    print("1. ORB (Oriented FAST and Rotated BRIEF)")
    print("2. SIFT (Scale-Invariant Feature Transform)")
    print("3. BRISK (Binary Robust Invariant Scalable Keypoints)")
    print("4. AKAZE (Accelerated-KAZE)")
    print("Press 'u' to upload new images")
    print("ESC to exit\n")
    
    while True:
        # Convert to grayscale for feature detection
        gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
        
        algorithm_name = algorithms[current_algorithm]
        keypoints1 = []
        keypoints2 = []
        descriptors1 = None
        descriptors2 = None
        
        try:
            if algorithm_name == 'ORB':
                # Initialize ORB detector
                orb = cv2.ORB_create(nfeatures=1000)
                keypoints1, descriptors1 = orb.detectAndCompute(gray1, None)
                keypoints2, descriptors2 = orb.detectAndCompute(gray2, None)
                
            elif algorithm_name == 'SIFT':
                # Initialize SIFT detector
                sift = cv2.SIFT_create()
                keypoints1, descriptors1 = sift.detectAndCompute(gray1, None)
                keypoints2, descriptors2 = sift.detectAndCompute(gray2, None)
                
            elif algorithm_name == 'BRISK':
                # Initialize BRISK detector
                brisk = cv2.BRISK_create()
                keypoints1, descriptors1 = brisk.detectAndCompute(gray1, None)
                keypoints2, descriptors2 = brisk.detectAndCompute(gray2, None)
                
            elif algorithm_name == 'AKAZE':
                # Initialize AKAZE detector
                akaze = cv2.AKAZE_create()
                keypoints1, descriptors1 = akaze.detectAndCompute(gray1, None)
                keypoints2, descriptors2 = akaze.detectAndCompute(gray2, None)
                
        except Exception as e:
            print(f"Error with {algorithm_name}: {e}")
            # Fallback to ORB
            orb = cv2.ORB_create(nfeatures=1000)
            keypoints1, descriptors1 = orb.detectAndCompute(gray1, None)
            keypoints2, descriptors2 = orb.detectAndCompute(gray2, None)
            algorithm_name = 'ORB (Fallback)'
        
        # Draw keypoints on images
        img1_with_kp = cv2.drawKeypoints(img1, keypoints1, None, color=(0, 255, 0), 
                                        flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
        img2_with_kp = cv2.drawKeypoints(img2, keypoints2, None, color=(0, 255, 0), 
                                        flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
        
        # Feature matching
        if descriptors1 is not None and descriptors2 is not None and len(keypoints1) > 0 and len(keypoints2) > 0:
            # Create BFMatcher object
            if algorithm_name == 'SIFT':
                bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=True)
            else:
                bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
            
            # Match descriptors
            matches = bf.match(descriptors1, descriptors2)
            
            # Sort matches by distance
            matches = sorted(matches, key=lambda x: x.distance)
            
            # Draw first 50 matches
            img_matches = cv2.drawMatches(img1, keypoints1, img2, keypoints2, 
                                         matches[:50], None, flags=2)
            
            # Create statistics
            match_stats = f"Keypoints: {len(keypoints1)}/{len(keypoints2)} | Matches: {len(matches)}"
            if matches:
                avg_distance = np.mean([m.distance for m in matches[:50]])
                match_stats += f" | Avg Distance: {avg_distance:.2f}"
            else:
                match_stats += " | No matches found"
            
        else:
            # Create empty matches image
            h = max(img1.shape[0], img2.shape[0])
            w = img1.shape[1] + img2.shape[1]
            img_matches = np.zeros((h, w, 3), dtype=np.uint8)
            img_matches[:img1.shape[0], :img1.shape[1]] = img1
            img_matches[:img2.shape[0], img1.shape[1]:] = img2
            match_stats = "No descriptors or keypoints found"
        
        # Create visualization
        top_row = np.hstack([img1_with_kp, img2_with_kp])
        
        # Add text information
        info_panel = np.zeros((100, img1_with_kp.shape[1] + img2_with_kp.shape[1], 3), dtype=np.uint8)
        cv2.putText(info_panel, f"Algorithm: {algorithm_name}", (20, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        cv2.putText(info_panel, match_stats, (20, 70), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # Combine all
        combined = np.vstack([top_row, img_matches, info_panel])
        
        # Add instructions
        cv2.putText(combined, "Press 1:ORB 2:SIFT 3:BRISK 4:AKAZE | u:Upload New Images | ESC: Exit", 
                   (10, combined.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        cv2.imshow(window_name, combined)
        
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
        elif key == ord('1'):
            current_algorithm = 0
        elif key == ord('2'):
            current_algorithm = 1
        elif key == ord('3'):
            current_algorithm = 2
        elif key == ord('4'):
            current_algorithm = 3
        elif key == ord('u'):  # Upload new images
            cv2.destroyWindow(window_name)
            return feature_detection_matching_window()  # Restart the function
    
    cv2.destroyWindow(window_name)

# ============== FEATURE 10: IMAGE STITCHING WITH FILE UPLOAD ==============
def image_stitching_window():
    """Feature 10: Image Stitching - Panorama Creation with file upload"""
    window_name = "10: Image Stitching (Panorama)"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 1200, 700)
    
    print("\n" + "="*60)
    print("IMAGE STITCHING - PANORAMA CREATION")
    print("="*60)
    print("Please select images for panorama stitching...")
    print("Select at least 2 overlapping images for best results.")
    
    # Ask user to select images
    files = select_files("Select images for panorama", 
                         [("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.JPG *.JPEG *.PNG")])
    
    if len(files) < 2:
        print("Please select at least two images for panorama stitching!")
        # Show error message
        error_img = np.zeros((500, 800, 3), dtype=np.uint8)
        cv2.putText(error_img, "Please select at least 2 images for panorama", 
                   (100, 200), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        cv2.putText(error_img, "Press ESC to return to menu", 
                   (100, 250), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)
        cv2.imshow(window_name, error_img)
        cv2.waitKey(3000)
        cv2.destroyWindow(window_name)
        return
    
    # Load images
    images = []
    failed_images = []
    
    for i, file in enumerate(files):
        img = cv2.imread(file)
        if img is not None:
            # Resize if too large for processing
            if img.shape[0] > 1000 or img.shape[1] > 1000:
                scale = 1000 / max(img.shape[0], img.shape[1])
                new_h = int(img.shape[0] * scale)
                new_w = int(img.shape[1] * scale)
                img = cv2.resize(img, (new_w, new_h))
            images.append(img)
            print(f"Loaded: {os.path.basename(file)} - Size: {img.shape[1]}x{img.shape[0]}")
        else:
            failed_images.append(os.path.basename(file))
    
    if failed_images:
        print(f"Failed to load: {failed_images}")
    
    if len(images) < 2:
        print("Not enough valid images loaded!")
        return
    
    print(f"Loaded {len(images)} images for panorama stitching")
    print("Attempting to stitch images...")
    
    try:
        # Create Stitcher object
        stitcher = cv2.Stitcher_create(cv2.Stitcher_SCANS)
        
        # Try to stitch images
        status, panorama = stitcher.stitch(images)
        
        if status == cv2.Stitcher_OK:
            print("✓ Panorama created successfully!")
            print(f"Panorama size: {panorama.shape[1]}x{panorama.shape[0]}")
            
            # Display individual images and panorama
            # Create a grid of individual images (2 per row)
            rows = []
            max_width = 0
            
            for i in range(0, len(images), 2):
                row_images = images[i:i+2]
                # Make sure all images in the row have the same height
                max_h = max(img.shape[0] for img in row_images)
                resized_row = []
                
                for img in row_images:
                    scale = max_h / img.shape[0]
                    new_w = int(img.shape[1] * scale)
                    resized = cv2.resize(img, (new_w, max_h))
                    resized_row.append(resized)
                
                row = np.hstack(resized_row)
                rows.append(row)
                max_width = max(max_width, row.shape[1])
            
            # Make all rows the same width
            for i in range(len(rows)):
                if rows[i].shape[1] < max_width:
                    padding = max_width - rows[i].shape[1]
                    rows[i] = np.hstack([rows[i], np.zeros((rows[i].shape[0], padding, 3), dtype=np.uint8)])
            
            individual_display = np.vstack(rows) if rows else np.zeros((100, 100, 3), dtype=np.uint8)
            
            # Resize panorama if too large for display
            display_panorama = panorama.copy()
            if display_panorama.shape[1] > 1200:
                scale = 1200 / display_panorama.shape[1]
                new_h = int(display_panorama.shape[0] * scale)
                display_panorama = cv2.resize(display_panorama, (1200, new_h))
            
            # Create comparison view
            combined_height = individual_display.shape[0] + display_panorama.shape[0] + 50
            combined_width = max(individual_display.shape[1], display_panorama.shape[1])
            
            comparison = np.zeros((combined_height, combined_width, 3), dtype=np.uint8)
            
            # Place individual images
            ind_x = (combined_width - individual_display.shape[1]) // 2
            comparison[0:individual_display.shape[0], ind_x:ind_x+individual_display.shape[1]] = individual_display
            
            # Place panorama
            pan_y = individual_display.shape[0] + 20
            pan_x = (combined_width - display_panorama.shape[1]) // 2
            comparison[pan_y:pan_y+display_panorama.shape[0], pan_x:pan_x+display_panorama.shape[1]] = display_panorama
            
            # Add labels
            cv2.putText(comparison, f"Individual Images ({len(images)} total)", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            cv2.putText(comparison, "Stitched Panorama", (pan_x + 10, pan_y + 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
            
            # Add panorama info
            info_text = f"Panorama Size: {panorama.shape[1]}x{panorama.shape[0]} | Status: SUCCESS"
            cv2.putText(comparison, info_text, (10, comparison.shape[0] - 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
            
            # Save panorama
            cv2.imwrite('panorama_result.jpg', panorama)
            print("Panorama saved as 'panorama_result.jpg'")
            
        else:
            print(f"✗ Panorama stitching failed with status: {status}")
            comparison = np.zeros((600, 800, 3), dtype=np.uint8)
            cv2.putText(comparison, "PANORAMA STITCHING FAILED", (100, 200), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            cv2.putText(comparison, f"Status Code: {status}", (100, 250), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 1)
            cv2.putText(comparison, "Possible reasons: Not enough overlap between images", 
                       (100, 300), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
            
            # Show individual images anyway
            if len(images) > 0:
                # Create a simple display of first 4 images
                display_images = images[:min(4, len(images))]
                resized_images = []
                for img in display_images:
                    resized = cv2.resize(img, (200, 150))
                    resized_images.append(resized)
                
                img_grid = np.vstack([
                    np.hstack(resized_images[:2]),
                    np.hstack(resized_images[2:]) if len(resized_images) > 2 else np.zeros((150, 400, 3), dtype=np.uint8)
                ])
                
                grid_x = (comparison.shape[1] - img_grid.shape[1]) // 2
                grid_y = 350
                comparison[grid_y:grid_y+img_grid.shape[0], grid_x:grid_x+img_grid.shape[1]] = img_grid
                
    except Exception as e:
        print(f"Error during stitching: {e}")
        comparison = np.zeros((600, 800, 3), dtype=np.uint8)
        cv2.putText(comparison, "STITCHING ERROR", (100, 200), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.putText(comparison, str(e)[:100], (100, 250), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Add instructions
    cv2.putText(comparison, "Press ESC to return to menu | 'u' to upload new images", 
               (10, comparison.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    cv2.imshow(window_name, comparison)
    
    while True:
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
        elif key == ord('u'):  # Upload new images
            cv2.destroyWindow(window_name)
            return image_stitching_window()  # Restart with new images
    
    cv2.destroyWindow(window_name)

# ============== FEATURE 11: FIXED OPTICAL FLOW (LUCAS-KANADE) ==============
def optical_flow_window():
    """Feature 11: Optical Flow - Lucas-Kanade method (FIXED DIMENSIONS)"""
    window_name = "11: Optical Flow (Lucas-Kanade)"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 800, 600)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam not available!")
        cv2.putText(np.zeros((300, 600, 3), dtype=np.uint8), "Webcam not available!", 
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imshow(window_name, np.zeros((300, 600, 3), dtype=np.uint8))
        cv2.waitKey(2000)
        return
    
    # Parameters for ShiTomasi corner detection
    feature_params = dict(maxCorners=100,
                         qualityLevel=0.3,
                         minDistance=7,
                         blockSize=7)
    
    # Parameters for Lucas-Kanade optical flow
    lk_params = dict(winSize=(15, 15),
                     maxLevel=2,
                     criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 0.03))
    
    # Create random colors for drawing tracks
    color = np.random.randint(0, 255, (100, 3))
    
    # Take first frame and find corners in it
    ret, old_frame = cap.read()
    if not ret:
        return
    
    old_frame = cv2.flip(old_frame, 1)
    # Resize to fixed dimensions to avoid dimension mismatches
    old_frame = cv2.resize(old_frame, (640, 480))
    old_gray = cv2.cvtColor(old_frame, cv2.COLOR_BGR2GRAY)
    p0 = cv2.goodFeaturesToTrack(old_gray, mask=None, **feature_params)
    
    # Create a mask image for drawing purposes
    mask = np.zeros_like(old_frame)
    
    print(f"Opening {window_name}")
    print("Move your hand or an object in front of the camera to see optical flow")
    print("Press 'r' to reset tracking points")
    print("Press ESC to exit")
    
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame = cv2.flip(frame, 1)
        frame = cv2.resize(frame, (640, 480))  # Resize to fixed dimensions
        frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Calculate optical flow
        if p0 is not None and len(p0) > 0:
            p1, st, err = cv2.calcOpticalFlowPyrLK(old_gray, frame_gray, p0, None, **lk_params)
            
            # Select good points
            if p1 is not None:
                good_new = p1[st == 1]
                good_old = p0[st == 1]
                
                # Draw the tracks
                for i, (new, old) in enumerate(zip(good_new, good_old)):
                    a, b = new.ravel()
                    c, d = old.ravel()
                    
                    # Draw line from old to new position
                    mask = cv2.line(mask, (int(a), int(b)), (int(c), int(d)), color[i].tolist(), 2)
                    # Draw circle at new position
                    frame = cv2.circle(frame, (int(a), int(b)), 5, color[i].tolist(), -1)
                
                # Update the previous frame and previous points
                old_gray = frame_gray.copy()
                p0 = good_new.reshape(-1, 1, 2)
            else:
                # Reset if no good points
                p0 = cv2.goodFeaturesToTrack(frame_gray, mask=None, **feature_params)
                mask = np.zeros_like(frame)
        else:
            # Detect new features
            p0 = cv2.goodFeaturesToTrack(frame_gray, mask=None, **feature_params)
            mask = np.zeros_like(frame)
        
        # Combine frame with optical flow visualization
        output = cv2.add(frame, mask)
        
        # Create visualization with multiple views
        # Resize all images to same dimensions
        target_size = (320, 240)
        
        # Resize images
        frame_resized = cv2.resize(frame, target_size)
        output_resized = cv2.resize(output, target_size)
        
        # Create grayscale view
        gray_resized = cv2.cvtColor(frame_gray, cv2.COLOR_GRAY2BGR)
        gray_resized = cv2.resize(gray_resized, target_size)
        
        # Create frame difference view
        if frame_count > 0:
            # Calculate frame difference
            frame_diff = cv2.absdiff(old_gray, frame_gray)
            frame_diff_colored = cv2.applyColorMap(frame_diff, cv2.COLORMAP_JET)
            frame_diff_resized = cv2.resize(frame_diff_colored, target_size)
        else:
            frame_diff_resized = np.zeros((target_size[1], target_size[0], 3), dtype=np.uint8)
        
        # Create 2x2 grid - FIXED: All images now have same dimensions
        top_row = np.hstack([frame_resized, output_resized])
        bottom_row = np.hstack([gray_resized, frame_diff_resized])
        combined = np.vstack([top_row, bottom_row])
        
        # Add labels
        cv2.putText(combined, "Original", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(combined, "Optical Flow", (target_size[0] + 10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(combined, "Grayscale", (10, target_size[1] + 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(combined, "Motion Heatmap", (target_size[0] + 10, target_size[1] + 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Add tracking info
        track_points = len(p0) if p0 is not None else 0
        cv2.putText(combined, f"Tracking Points: {track_points}", (10, combined.shape[0] - 80), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
        
        # Add instructions
        cv2.putText(combined, "Press 'r': Reset tracking | ESC: Exit", 
                   (10, combined.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        cv2.imshow(window_name, combined)
        
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
        elif key == ord('r'):  # Reset
            p0 = cv2.goodFeaturesToTrack(frame_gray, mask=None, **feature_params)
            mask = np.zeros_like(frame)
            print("Tracking points reset!")
        
        frame_count += 1
    
    cap.release()
    cv2.destroyWindow(window_name)

def fixed_background_remover_window():
    """Feature 12: Fixed Background Remover - Only changes background, keeps you visible"""
    window_name = "12: Background Remover (Green Screen Style)"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 900, 500)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam not available!")
        cv2.putText(np.zeros((300, 600, 3), dtype=np.uint8), "Webcam not available!", 
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imshow(window_name, np.zeros((300, 600, 3), dtype=np.uint8))
        cv2.waitKey(2000)
        return
    
    # Background options
    backgrounds = [
        'Original', 
        'Blur', 
        'Black', 
        'White', 
        'Green Screen',
        'Blue Gradient',
        'Sunset',
        'Space',
        'Beach',
        'Forest'
    ]
    
    current_bg = 0
    
    # Store the first frame as initial background
    ret, initial_frame = cap.read()
    if not ret:
        return
    
    # Flip for mirror effect
    initial_frame = cv2.flip(initial_frame, 1)
    static_background = initial_frame.copy()
    
    # Background subtractor for motion detection
    fgbg = cv2.createBackgroundSubtractorMOG2(history=100, varThreshold=50, detectShadows=False)
    
    # Pre-load some background images
    bg_images = {}
    h, w = initial_frame.shape[:2]
    
    print(f"Opening {window_name}")
    print("This uses a STATIC background capture method.")
    print("Stand in front of camera, then press 'c' to")
    print ("capture background WITHOUT you.")
    print("Then step back into frame to see the effect!")
    print("Press 1-0 to change background, ESC to exit")
    
    background_captured = False
    use_static_bg = True  # Use static background instead of background subtraction
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Flip for mirror effect
        frame = cv2.flip(frame, 1)
        
        if not background_captured:
            # Show instructions for capturing background
            instruction_frame = frame.copy()
            cv2.putText(instruction_frame, "Step OUT of frame and press 'c' to capture background", 
                       (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            cv2.putText(instruction_frame, "Then step BACK into frame to see background replacement", 
                       (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            cv2.putText(instruction_frame, "Press 'c' to capture background | ESC to cancel", 
                       (50, frame.shape[0] - 50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
            
            cv2.imshow(window_name, instruction_frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('c'):
                static_background = frame.copy()
                background_captured = True
                print("Background captured! Now step into frame.")
                continue
            elif key == 27:
                break
            continue
        
        # Once background is captured, apply background replacement
        # Create foreground mask by comparing current frame with static background
        diff = cv2.absdiff(frame, static_background)
        diff_gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        
        # Apply threshold to get mask
        _, mask = cv2.threshold(diff_gray, 30, 255, cv2.THRESH_BINARY)
        
        # Apply morphological operations to clean up mask
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        mask = cv2.dilate(mask, kernel, iterations=2)
        
        # Apply Gaussian blur to smooth edges
        mask = cv2.GaussianBlur(mask, (5, 5), 0)
        
        # Create inverse mask for background
        mask_inv = cv2.bitwise_not(mask)
        
        # Prepare selected background
        h, w = frame.shape[:2]
        
        if current_bg == 0:  # Original
            background = static_background.copy()
        elif current_bg == 1:  # Blur
            background = cv2.GaussianBlur(static_background, (51, 51), 0)
        elif current_bg == 2:  # Black
            background = np.zeros((h, w, 3), dtype=np.uint8)
        elif current_bg == 3:  # White
            background = np.ones((h, w, 3), dtype=np.uint8) * 255
        elif current_bg == 4:  # Green Screen
            background = np.zeros((h, w, 3), dtype=np.uint8)
            background[:] = (0, 255, 0)
        elif current_bg == 5:  # Blue Gradient
            if 5 not in bg_images:
                gradient = np.zeros((h, w, 3), dtype=np.uint8)
                for i in range(h):
                    blue_intensity = int(255 * i / h)
                    gradient[i, :] = (blue_intensity, blue_intensity//2, 255 - blue_intensity//2)
                bg_images[5] = gradient
            background = bg_images[5]
        elif current_bg == 6:  # Sunset
            if 6 not in bg_images:
                sunset = np.zeros((h, w, 3), dtype=np.uint8)
                for i in range(h):
                    # Orange to purple gradient
                    r = int(255 * (h - i) / h)
                    g = int(100 * (h - i) / h)
                    b = int(200 * i / h)
                    sunset[i, :] = (b, g, r)
                bg_images[6] = sunset
            background = bg_images[6]
        elif current_bg == 7:  # Space
            if 7 not in bg_images:
                space = np.zeros((h, w, 3), dtype=np.uint8)
                space[:] = (10, 10, 30)  # Dark blue
                # Add stars
                for _ in range(100):
                    x = np.random.randint(0, w)
                    y = np.random.randint(0, h)
                    size = np.random.randint(1, 3)
                    brightness = np.random.randint(200, 255)
                    cv2.circle(space, (x, y), size, (brightness, brightness, brightness), -1)
                bg_images[7] = space
            background = bg_images[7]
        elif current_bg == 8:  # Beach (simplified)
            if 8 not in bg_images:
                beach = np.zeros((h, w, 3), dtype=np.uint8)
                # Sky (top 60%)
                beach[0:int(h*0.6), :] = (255, 200, 100)  # Light blue sky
                # Sea (middle 20%)
                beach[int(h*0.6):int(h*0.8), :] = (200, 150, 50)  # Blue sea
                # Sand (bottom 20%)
                beach[int(h*0.8):, :] = (100, 200, 255)  # Yellow sand
                bg_images[8] = beach
            background = bg_images[8]
        elif current_bg == 9:  # Forest
            if 9 not in bg_images:
                forest = np.zeros((h, w, 3), dtype=np.uint8)
                # Green gradient
                for i in range(h):
                    green_intensity = int(100 + 155 * i / h)
                    forest[i, :] = (0, green_intensity, 0)
                bg_images[9] = forest
            background = bg_images[9]
        
        # Extract foreground (you) using mask
        foreground = cv2.bitwise_and(frame, frame, mask=mask)
        
        # Extract background using inverse mask
        background_part = cv2.bitwise_and(background, background, mask=mask_inv)
        
        # Combine foreground and background
        result = cv2.add(foreground, background_part)
        
        # Create mask visualization
        mask_visual = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
        
        # Create combined view
        top_row = np.hstack([frame, result])
        bottom_row = np.hstack([mask_visual, background])
        combined = np.vstack([top_row, bottom_row])
        
        # Add labels
        cv2.putText(combined, "Original (You + Background)", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(combined, f"Result: {backgrounds[current_bg]}", 
                   (w + 10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(combined, "Foreground Mask (White=You)", (10, h + 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(combined, "Selected Background", (w + 10, h + 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Add instructions
        bg_keys = "1:Orig 2:Blur 3:Black 4:White 5:Green 6:Gradient 7:Sunset 8:Space 9:Beach 0:Forest"
        cv2.putText(combined, bg_keys, 
                   (10, combined.shape[0] - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        cv2.putText(combined, "Press 1-0 to change background | ESC to exit", 
                   (10, combined.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        cv2.imshow(window_name, combined)
        
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
        elif ord('1') <= key <= ord('9'):
            current_bg = key - ord('1')
        elif key == ord('0'):
            current_bg = 9
        elif key == ord('c'):  # Re-capture background
            static_background = frame.copy()
            print("Background re-captured!")
    
    cap.release()
    cv2.destroyWindow(window_name)

# ============== MAIN MENU WINDOW ==============
def create_main_menu():
    """Create the main menu window with buttons for all features"""
    window_name = "OpenCV Lab - Complete Modules 1-5"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 1200, 800)
    
    # Features list - Now 11 features covering all 5 modules
    features = [
        ("1: Image Negative", image_negative_window),
        ("2: Video Effects", video_effects_window),
        ("3: Motion Detector", motion_detector_window),
        ("4: Face Detection", face_detection_window),
        ("5: Color Detection", color_detection_window),
        ("6: Drawing on Webcam", improved_webcam_drawing_window),
        ("7: Object Tracker", fixed_object_tracker_window),
        ("8: Background Remover", fixed_background_remover_window),
        ("8.0: Feature Detection & Matching", feature_detection_matching_window),
        ("9.0: Image Stitching", image_stitching_window),
        ("10.0: Optical Flow", optical_flow_window),
        ("11.0: Fixed Background Remover", fixed_background_remover_window),  # Optional additional feature
    ]
    
    # Create menu background
    menu = np.zeros((800, 1200, 3), dtype=np.uint8)
    cv2.rectangle(menu, (0, 0), (1200, 800), (40, 40, 60), -1)
    
    # Add title with module information
    cv2.putText(menu, "Junaid Manzoor Project of OpenCV ", (150, 60), 
               cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
   
    
    # Draw module sections
    modules = [
        ("MODULE ", (50, 150), (0, 255, 0)),
        ("MODULE ", (600, 150), (255, 0, 255))
    ]
    
    for module_name, (x, y), color in modules:
        cv2.putText(menu, module_name, (x, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.0, color, 2)
    
    # Create buttons in two columns
    buttons = []
    button_width, button_height = 400, 70
    left_margin, right_margin = 50, 600
    top_margin = 200
    spacing = 20
    
    # First column (Features 1-8) - Modules 1-4
    for i in range(8):
        row = i
        x1 = left_margin
        y1 = top_margin + row * (button_height + spacing)
        x2 = x1 + button_width
        y2 = y1 + button_height
        
        # Draw button
        color_b = 100 + i * 15
        color_g = 150 + i * 10
        color_r = 50 + i * 20
        cv2.rectangle(menu, (x1, y1), (x2, y2), (color_b, color_g, color_r), -1)
        cv2.rectangle(menu, (x1, y1), (x2, y2), (200, 200, 200), 2)
        
        # Add button number and name
        cv2.putText(menu, features[i][0], (x1 + 10, y1 + 30), 
                   cv2.FONT_HERSHEY_COMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(menu, f"Module {min(4, i//2 + 1)}", (x1 + 10, y1 + 50), 
                   cv2.FONT_HERSHEY_COMPLEX, 0.4, (200, 200, 200), 1)
        
        buttons.append(((x1, y1, x2, y2), features[i]))
    
    # Second column (Features 9-11) - Module 5 (only 3 buttons now)
    for i in range(8, 12):
        row = i - 8
        x1 = right_margin
        y1 = top_margin + row * (button_height + spacing)
        x2 = x1 + button_width
        y2 = y1 + button_height
        
        # Draw button with different color for Module 5
        color_b = 100 + (i-8) * 30
        color_g = 50 + (i-8) * 15
        color_r = 150 + (i-8) * 20
        cv2.rectangle(menu, (x1, y1), (x2, y2), (color_b, color_g, color_r), -1)
        cv2.rectangle(menu, (x1, y1), (x2, y2), (255, 255, 100), 2)  # Yellow border for Module 5
        
        # Add button number and name
        cv2.putText(menu, features[i][0], (x1 + 10, y1 + 30), 
                   cv2.FONT_HERSHEY_COMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(menu, "Module 5", (x1 + 10, y1 + 50), 
                   cv2.FONT_HERSHEY_COMPLEX, 0.4, (255, 255, 100), 1)
        
        buttons.append(((x1, y1, x2, y2), features[i]))
    
  
    
    # Add instructions
    cv2.putText(menu, "INSTRUCTIONS:", (700, 730), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
    cv2.putText(menu, "1. Click any button to open that feature", (700, 755), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.putText(menu, "2. In feature windows, press ESC to return here", (700, 775), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.putText(menu, "3. Press 'q' in main menu to quit application", (700, 795), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    return window_name, menu, buttons

# ============== MAIN APPLICATION ==============
def main():
    print("\n" + "="*80)
    print("="*80)
    print("ALL MODULES COMPLETE:")
    print("Module 1: OpenCV Ecosystem & Basic Operations ✓")
    print("Module 2: Image Processing Fundamentals ✓")
    print("Module 3: Image Segmentation & Contours ✓")
    print("Module 4: Machine Learning with OpenCV ✓")
    print("Module 5: Topics ✓")
    print("="*80)
    print("\nFEATURES AVAILABLE (11 Total):")
    print("\nMODULES 1-4 (Basics & ML):")
    print("  1. Image Negative - Create negative of webcam feed")
    print("  2. Video Effects - 12 real-time video filters")
    print("  3. Motion Detector - Detect moving objects")
    print("  4. Face Detection - Detect faces, eyes and smiles")
    print("  5. Color Detection - Detect 6 colors with adjustable threshold")
    print("  6. Drawing on Webcam - Clean sidebar interface with undo feature")
    print("  7. Object Tracker - Static background capture method")
    
    
    print("\nMODULE 5 ")
    print("  8. Feature Detection & Matching - Upload 2 images, SIFT/ORB algorithms")
    print("  9. Image Stitching - Upload multiple images for panorama creation")
    print(" 10. Optical Flow - Lucas-Kanade method with fixed dimensions")
    print(" 11. Fixed Background Remover - Only changes background, keeps you visible (Optional)")
    print("="*80)
    print("\nIMPORTANT NOTES:")
    print("- Features 9 & 10 will open file dialogs to select images")
    print("- Feature 11 now has fixed dimensions to avoid errors")
    print("- All dimension mismatch errors are fixed")
    print("="*80)
    print("\nOpening Main Menu Window...")
    
    # Create and display main menu
    window_name, menu, buttons = create_main_menu()
    
    # Mouse callback function
    def mouse_callback(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            for (x1, y1, x2, y2), (feature_name, feature_func) in buttons:
                if x1 <= x <= x2 and y1 <= y <= y2:
                    print(f"\n{'='*60}")
                    print(f"Opening {feature_name}")
                    print(f"{'='*60}")
                    
                    # Close main menu temporarily
                    cv2.destroyWindow(window_name)
                    
                    # Run the selected feature
                    try:
                        feature_func()
                    except Exception as e:
                        print(f"Error running {feature_name}: {e}")
                        # Show error message
                        error_window = np.zeros((300, 600, 3), dtype=np.uint8)
                        cv2.putText(error_window, f"Error running {feature_name}", 
                                   (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                        cv2.putText(error_window, str(e), (50, 150), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                        cv2.putText(error_window, "Press any key to continue", 
                                   (50, 250), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 1)
                        cv2.imshow("Error", error_window)
                        cv2.waitKey(3000)
                        cv2.destroyWindow("Error")
                    
                    # Recreate main menu
                    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
                    cv2.resizeWindow(window_name, 1200, 800)
                    cv2.setMouseCallback(window_name, mouse_callback)
                    cv2.imshow(window_name, menu)
                    break
    
    cv2.setMouseCallback(window_name, mouse_callback)
    
    while True:
        cv2.imshow(window_name, menu)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == 27:  # 'q' or ESC to quit
            print("\n" + "="*80)
            print("Thank you for using OpenCV Computer Vision Lab!")
            print("All 5 Modules Completed Successfully!")
            print("="*80)
            break
    
    cv2.destroyAllWindows()

# ============== RUN THE APPLICATION ==============
if __name__ == "__main__":
    # Check if OpenCV is properly installed
    print(f"OpenCV Version: {cv2.__version__}")
    
    # Check webcam availability
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        print("Webcam: Available ✓")
        cap.release()
    else:
        print("Webcam: Not available ✗")
        print("Note: Some features require webcam")
    
    # Run the main application
    main()

