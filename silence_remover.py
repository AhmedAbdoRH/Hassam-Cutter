import os
import sys
import argparse
import numpy as np
import librosa
from moviepy.editor import VideoFileClip, concatenate_videoclips
from tqdm import tqdm
import tempfile
import warnings
warnings.filterwarnings("ignore")

def detect_silence(audio_path, silence_threshold=-40, min_silence_duration=0.5, window_size=0.1):
    """Detect silent parts in the audio with better accuracy."""
    # Load audio file with librosa
    y, sr = librosa.load(audio_path, sr=None, mono=True)
    
    # Convert to dB
    S = np.abs(librosa.stft(y))
    db = librosa.amplitude_to_db(S, ref=np.max)
    
    # Calculate frame length and hop length
    frame_length = int(sr * window_size)
    hop_length = frame_length // 4
    
    # Calculate RMS energy for each frame
    rms = librosa.feature.rms(y=y, frame_length=frame_length, hop_length=hop_length)[0]
    rms_db = librosa.amplitude_to_db(rms, ref=np.max)
    
    # Find silent frames
    silent_frames = np.where(rms_db < silence_threshold)[0]
    
    # Convert frames to time
    times = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=hop_length)
    
    # Find silent ranges
    silent_ranges = []
    if len(silent_frames) > 0:
        start_idx = silent_frames[0]
        for i in range(1, len(silent_frames)):
            if silent_frames[i] != silent_frames[i-1] + 1:
                duration = times[silent_frames[i-1]] - times[start_idx] + (times[1] - times[0])
                if duration >= min_silence_duration:
                    silent_ranges.append((times[start_idx], times[silent_frames[i-1]]))
                start_idx = silent_frames[i]
        
        # Add the last range
        duration = times[silent_frames[-1]] - times[start_idx] + (times[1] - times[0])
        if duration >= min_silence_duration:
            silent_ranges.append((times[start_idx], times[silent_frames[-1]]))
    
    # Invert to get non-silent ranges
    non_silent_ranges = []
    prev_end = 0.0
    
    for start, end in silent_ranges:
        if start > prev_end:
            non_silent_ranges.append((prev_end, start))
        prev_end = end
    
    # Add the last non-silent range if any
    if prev_end < times[-1]:
        non_silent_ranges.append((prev_end, times[-1]))
    
    # Filter out very short non-silent ranges (less than 0.3 seconds)
    non_silent_ranges = [(s, e) for s, e in non_silent_ranges if (e - s) >= 0.3]
    
    return non_silent_ranges

def remove_silence(input_video, output_video, silence_threshold=-40, use_hevc=False):
    """Remove silent parts from the video."""
    try:
        # Create a temporary directory for intermediate files
        with tempfile.TemporaryDirectory() as temp_dir:
            print("Loading video...")
            video = VideoFileClip(input_video)
            duration = video.duration
            
            # Extract audio
            print("Extracting audio...")
            temp_audio = os.path.join(temp_dir, "temp_audio.wav")
            video.audio.write_audiofile(temp_audio, logger=None, verbose=False)
            
            # Detect non-silent ranges
            print("Detecting non-silent parts...")
            non_silent_ranges = detect_silence(temp_audio, silence_threshold)
            
            if not non_silent_ranges:
                print("No non-silent parts detected. The video might be completely silent.")
                return False
            
            print(f"Found {len(non_silent_ranges)} non-silent segments.")
            
            # Create subclips for non-silent ranges
            clips = []
            for i, (start, end) in enumerate(non_silent_ranges, 1):
                # Add a small buffer (0.1 seconds) before and after
                start = max(0, start - 0.1)
                end = min(duration, end + 0.1)
                print(f"Processing segment {i}: {start:.2f}s - {end:.2f}s (duration: {end-start:.2f}s)")
                clips.append(video.subclip(start, end))
            
            # Concatenate non-silent clips
            print("Combining segments...")
            final_clip = concatenate_videoclips(clips)
            
            # Write the output video with optimized high quality settings
            if use_hevc:
                print("Saving output video with HIGH quality settings (H.265 HEVC)...")
                codec = 'libx265'
                preset = 'medium'
                ffmpeg_params = [
                    '-crf', '18',  # High quality
                    '-preset', 'medium',  # Balanced speed/quality
                    '-tune', 'grain',  # Good for video content
                    '-pix_fmt', 'yuv420p',  # Standard 8-bit format for compatibility
                    '-profile:v', 'main',  # Main profile for compatibility
                    '-movflags', '+faststart'
                ]
            else:
                print("Saving output video with HIGH quality settings (H.264)...")
                codec = 'libx264'
                preset = 'slow'
                ffmpeg_params = [
                    '-crf', '16',  # High quality
                    '-preset', 'slow',  # Good quality/speed balance
                    '-tune', 'film',  # Good for video content
                    '-pix_fmt', 'yuv420p',  # Standard format
                    '-profile:v', 'high',  # High profile
                    '-level', '4.1',  # High level
                    '-movflags', '+faststart',
                    '-x264opts', 'ref=5:bframes=5:b-adapt=2:me=umh:subme=8:aq-mode=3'
                ]
                
            final_clip.write_videofile(
                output_video,
                codec=codec,
                audio_codec='aac',
                temp_audiofile=os.path.join(temp_dir, 'temp-audio.m4a'),
                remove_temp=True,
                threads=4,
                verbose=False,
                logger=None,
                # Optimized quality settings
                bitrate='8000k',  # High bitrate
                preset=preset,
                audio_bitrate='320k',  # High quality audio
                ffmpeg_params=ffmpeg_params
            )
            
            # حفظ مدة الفيديو النهائي قبل إغلاقه
            final_duration = final_clip.duration
            
            # Close clips to free resources
            video.close()
            final_clip.close()
            
            print(f"\nProcessing complete! Silent parts have been removed.")
            print(f"Original duration: {duration:.2f}s")
            print(f"New duration: {final_duration:.2f}s")
            print(f"Removed {duration - final_duration:.2f} seconds of silence.")
            
            return True
            
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return False

def main():
    parser = argparse.ArgumentParser(description='Remove silence from videos')
    parser.add_argument('input_video', help='Input video file path')
    parser.add_argument('output_video', help='Output video file path')
    parser.add_argument('--threshold', type=float, default=-40,
                      help='Silence threshold in dB (lower = more sensitive, default: -40)')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input_video):
        print(f"Error: Input file '{args.input_video}' not found.")
        sys.exit(1)
    
    print(f"Processing {os.path.basename(args.input_video)}...")
    success = remove_silence(args.input_video, args.output_video, args.threshold)
    
    if success:
        print(f"\nSuccess! Output saved to: {os.path.abspath(args.output_video)}")
    else:
        print("\nProcessing completed with issues. The output might not be as expected.")
        sys.exit(1)

if __name__ == "__main__":
    main()
