import os
import shutil
import PyInstaller.__main__
import sys

def build_executable():
    print("Starting build process...")
    
    # Clean up previous builds
    build_dirs = ['build', 'dist']
    for dir_name in build_dirs:
        if os.path.exists(dir_name):
            print(f"Removing existing {dir_name} directory...")
            shutil.rmtree(dir_name)
    
    # Create the build command
    build_cmd = [
        'gui.py',
        '--name=VideoSilenceRemover',
        '--onefile',
        '--windowed',
        '--icon=NONE',
        '--add-data=requirements.txt;.',
        '--hidden-import=pkg_resources.py2_warn',
        '--hidden-import=pkg_resources.markers',
        '--hidden-import=setuptools',
        '--hidden-import=setuptools.version',
        '--hidden-import=pkg_resources._vendor.packaging',
        '--hidden-import=pkg_resources._vendor.packaging.version',
        '--hidden-import=pkg_resources._vendor.packaging.specifiers',
        '--hidden-import=pkg_resources._vendor.packaging.requirements',
        '--hidden-import=librosa',
        '--hidden-import=moviepy',
        '--hidden-import=customtkinter',
        '--hidden-import=soundfile',
        '--hidden-import=scipy',
        '--hidden-import=numpy',
        '--hidden-import=tqdm',
        '--clean'
    ]
    
    print("Building executable... (This may take several minutes)")
    try:
        PyInstaller.__main__.run(build_cmd)
        print("\nBuild completed successfully!")
        print(f"Executable created at: {os.path.abspath('dist/VideoSilenceRemover.exe')}")
    except Exception as e:
        print(f"Error during build: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    try:
        import PyInstaller
    except ImportError:
        print("PyInstaller is required for building the executable.")
        print("Installing PyInstaller...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
    
    if build_executable():
        print("\nTo distribute the application:")
        print("1. Copy the 'dist/VideoSilenceRemover.exe' file")
        print("2. The executable can be run on any Windows computer without Python installed")
        print("\nNote: The first run may take a while as it extracts all dependencies.")
    else:
        print("\nBuild failed. Please check the error messages above.")
