# ILOVEMOON 
ILOVEMOON is a simple Python tool that automatically scans through a folder full of images, finds the ones that actually have a moon in them, and copies them over to a new folder for you. It saves you the hassle of manually clicking through hundreds of dark photos.
## How it works 
It uses AI to do "zero-shot image classification." Basically, it looks at each picture and asks, "Is this a clear photo of a moon in the sky?" If the AI is at least 60% confident that it is, the script copies the image over to your selected output folder. 

## Prerequisites 
You'll need Python installed, along with a few libraries. You can install the required packages using pip:

```bash
pip install Pillow transformers torch
```
## Usage
To use, just download the exe file from the relaese section and run it
then you will see a option to select the input folder and output folder and then just let the magic happen
