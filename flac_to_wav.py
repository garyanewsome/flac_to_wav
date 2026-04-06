import os
import argparse
from pydub import AudioSegment

def convert_flac_to_wav(input_dir, output_dir=None, delete_original=False):
    # Ensure input path exists
    if not os.path.exists(input_dir):
        print(f"Error: Directory '{input_dir}' not found.")
        return

    if not os.path.isdir(input_dir):
        print(f"Error: Path '{input_dir}' must be a directory.")
        return

    # Set up output directory
    if output_dir is None:
        output_dir = input_dir
    else:
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        print(f"Using separate output directory: {output_dir}")

    converted_count = 0

    # Ensure ffmpeg isn't causing warnings by checking directly
    print("Scanning for FLAC files...")
    
    files = os.listdir(input_dir)
    flac_files = [f for f in files if f.lower().endswith('.flac')]
    
    if not flac_files:
         print(f"No FLAC files found in '{input_dir}'.")
         return
         
    for filename in flac_files:
        flac_path = os.path.join(input_dir, filename)
        wav_filename = filename[:-5] + ".wav" # strip .flac or .FLAC
        wav_path = os.path.join(output_dir, wav_filename)
        
        print(f"Converting: {filename}...")
        try:
            # Load and export via pydub (uses FFmpeg)
            audio = AudioSegment.from_file(flac_path, format="flac")
            audio.export(wav_path, format="wav")
            
            converted_count += 1
            
            # Post conversion actions
            if delete_original:
                os.remove(flac_path)
                print(f"  -> Replaced. Saved '{wav_filename}' and DELETED original.")
            else:
                if input_dir != output_dir:
                    print(f"  -> Copied. Saved '{wav_filename}' to output directory.")
                else:
                    print(f"  -> Copied. Saved '{wav_filename}' alongside original.")
                    
        except Exception as e:
            print(f"  -> Error converting {filename}: {e}")

    print(f"\nDone! Successfully processed {converted_count} file(s).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A Python tool to convert FLAC files to WAV format losslessly.")
    
    parser.add_argument("input_dir", help="Directory where your FLAC files are located.")
    parser.add_argument("-o", "--output", help="Optional: A separate output directory to store the new WAV files.", default=None)
    parser.add_argument("-d", "--delete", action="store_true", help="Optional: DANGER! Replace the original files by deleting the source FLACs after successful conversion.")
    
    args = parser.parse_args()
    
    # Let the user know the context 
    print(f"=== FLAC to WAV Converter ===")
    
    convert_flac_to_wav(args.input_dir, args.output, args.delete)
