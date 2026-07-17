import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
from transformers import pipeline

def select_folder(title):
    root = tk.Tk()
    root.withdraw() # Hide the main window
    
    # Force the dialog to appear on top
    root.attributes('-topmost', True)
    
    folder_path = filedialog.askdirectory(title=title)
    
    root.destroy()
    return folder_path

def process_images(input_folder, output_folder):
    # Initialize the zero-shot image classification pipeline
    # This uses OpenAI's CLIP model which is excellent for finding specific objects accurately
    print("\nLoading AI model... (This might take a moment and download the model if it's your first time running this)")
    try:
        classifier = pipeline("zero-shot-image-classification", model="openai/clip-vit-base-patch32")
    except Exception as e:
        print(f"Error loading model: {e}")
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Error", f"Failed to load AI model. Please ensure you have internet connection.\n{e}")
        root.destroy()
        return

    candidate_labels = ["a clear photo of a moon in the sky", "a photo without a moon"]
    
    # Supported image extensions
    valid_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    
    found_moon_count = 0
    total_images = 0

    print(f"\nScanning folder: {input_folder}")
    
    for root_dir, dirs, files in os.walk(input_folder):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in valid_extensions:
                file_path = os.path.join(root_dir, file)
                total_images += 1
                
                try:
                    # Open the image
                    image = Image.open(file_path)
                    
                    # Ensure image is in RGB mode (required for CLIP)
                    if image.mode != "RGB":
                        image = image.convert("RGB")
                    
                    # Perform classification
                    results = classifier(image, candidate_labels=candidate_labels)
                    
                    # The results are sorted by score in descending order
                    top_label = results[0]["label"]
                    top_score = results[0]["score"]
                    
                    # If the top label is our moon label and the confidence is reasonably high
                    if top_label == candidate_labels[0] and top_score > 0.60:
                        # Copy to output folder
                        dest_path = os.path.join(output_folder, file)
                        
                        # Handle duplicate filenames in the output folder
                        if os.path.exists(dest_path):
                            base, extension = os.path.splitext(file)
                            dest_path = os.path.join(output_folder, f"{base}_{total_images}{extension}")
                            
                        shutil.copy2(file_path, dest_path)
                        found_moon_count += 1
                        print(f"[MOON DETECTED] {file} (Confidence: {top_score:.2f}) -> Copied to output")
                    else:
                        print(f"[NO MOON]       {file} (Confidence: {top_score:.2f})")
                        
                except Exception as e:
                    print(f"Warning: Could not process {file_path}. Error: {e}")

    print("\n" + "-" * 40)
    print(f"Done! Processed {total_images} images.")
    print(f"Found {found_moon_count} images with a moon.")
    
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    messagebox.showinfo("Process Complete", f"Processed {total_images} images.\nFound {found_moon_count} images with a moon.")
    root.destroy()

def main():
    print("=" * 40)
    print("      Moon Image Detector Script")
    print("=" * 40)
    
    print("\nPlease select the INPUT folder containing your images.")
    input_folder = select_folder("Select Input Folder (contains your images)")
    if not input_folder:
        print("Input folder selection cancelled. Exiting...")
        return
    print(f"Input folder selected: {input_folder}")
        
    print("\nPlease select the OUTPUT folder to save moon images.")
    output_folder = select_folder("Select Output Folder (where to save moon images)")
    if not output_folder:
        print("Output folder selection cancelled. Exiting...")
        return
    print(f"Output folder selected: {output_folder}")
        
    if os.path.abspath(output_folder).startswith(os.path.abspath(input_folder)):
        print("\nWarning: Your output folder is inside the input folder!")
        print("The script will still work, but be careful with nested folders.")
    
    process_images(input_folder, output_folder)

if __name__ == "__main__":
    main()
