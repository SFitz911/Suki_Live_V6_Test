#!/usr/bin/env python3
import cv2
import numpy as np
import librosa
from PIL import Image, ImageDraw
import os

def create_talking_head(image_path, audio_path, output_path):
    """
    Create a simple talking head video by adding basic mouth movements
    """
    print("Loading audio...")
    # Load audio and get amplitude data
    y, sr = librosa.load(audio_path)
    duration = librosa.get_duration(y=y, sr=sr)
    
    # Create amplitude envelope for mouth movement
    hop_length = 512
    frame_length = 2048
    rms = librosa.feature.rms(y=y, frame_length=frame_length, hop_length=hop_length)[0]
    
    print("Loading image...")
    # Load and prepare image
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not load image: {image_path}")
    
    height, width = img.shape[:2]
    
    # Video settings
    fps = 25
    total_frames = int(duration * fps)
    
    # Create video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    print(f"Creating video with {total_frames} frames...")
    
    for frame_idx in range(total_frames):
        # Calculate current time
        current_time = frame_idx / fps
        
        # Get audio amplitude at current time
        audio_frame_idx = int((current_time / duration) * len(rms))
        audio_frame_idx = min(audio_frame_idx, len(rms) - 1)
        amplitude = rms[audio_frame_idx]
        
        # Create frame with mouth movement
        frame = img.copy()
        
        # Simple mouth animation - draw oval that changes size with audio
        mouth_center_x = width // 2
        mouth_center_y = int(height * 0.7)  # Approximate mouth position
        
        # Scale mouth opening based on audio amplitude
        mouth_width = int(20 + amplitude * 30)
        mouth_height = int(10 + amplitude * 15)
        
        # Draw mouth (simple oval)
        cv2.ellipse(frame, (mouth_center_x, mouth_center_y), 
                   (mouth_width, mouth_height), 0, 0, 360, (50, 50, 50), -1)
        
        out.write(frame)
        
        if frame_idx % 25 == 0:  # Print progress every second
            print(f"Progress: {frame_idx}/{total_frames} frames ({current_time:.1f}s)")
    
    out.release()
    print(f"Video saved to: {output_path}")
    
    # Add audio to video using ffmpeg
    print("Adding audio to video...")
    temp_video = output_path.replace('.mp4', '_temp.mp4')
    os.rename(output_path, temp_video)
    
    cmd = f"ffmpeg -i {temp_video} -i {audio_path} -c:v copy -c:a aac -shortest {output_path}"
    os.system(cmd)
    os.remove(temp_video)
    
    print("Done! Talking head video created.")

if __name__ == "__main__":
    # File paths - update these for your files
    image_path = "suki_portrait.png"
    audio_path = "suki-response.wav" 
    output_path = "suki_talking.mp4"
    
    try:
        create_talking_head(image_path, audio_path, output_path)
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure your image and audio files are uploaded to this directory.")
