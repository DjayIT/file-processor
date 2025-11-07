
'''
Name: DJ McAmis
Date: 9-18-2025
Assignment: WK4 - Creating a File Processing Object

Complete the script below to do the following:
1) Add your name, date, assignment number to the top of this script
2) Create a class named FileProcessor
   a) The Init method shall:
      i) verify the file exists
      ii) Extract key file system metadata from the file
          and store them as instance attribute
          i.e. FilePath, FileSize, MAC Times, Owner (UID), and Mode
   b) Create a GetFileHeader Method which will
      i) Extract the first 20 bytes of the header
         and store them in an instance attribute
   c) Create a PrintFileDetails Method which will
      i) Print the metadata
      ii) Print the hex representation of the header

3) Demonstrate the use of the new class
   a) prompt the user for a directory path
   b) using the os.listdir() method extract the filenames from the directory path
   c) Loop through each filename and instantiate and object using the FileProcessor Class
   d) Using the object
      i) invoke the GetFileHeader Method
      ii) invoke the PrintFileDetails Method

4) Submit
   NamingConvention: lastNameFirstInitial_Assignment_.ext
   for example:  hosmerC_WK3_script.py
                 hosmerC_WK3_screenshot.jpg
   A) Screenshot of the results in WingIDE
   B) Your Script
'''

''' Import Python Standard Libraries '''

import os                           # File system library
import time                         # Time Conversion Library
from binascii import hexlify        # hexlify module


class FileProcessor:
    ''' FileProcessor Class Defintion '''
    def __init__(self, path):
        ''' Class Constructor '''
        # Verify file exists and is a regular file
        if not os.path.isfile(path):
            raise FileNotFoundError(f"Not a file or not found: {path}")

        self.FilePath = os.path.abspath(path)

        # Extract filesystem metadata
        st = os.stat(self.FilePath, follow_symlinks=False)
        self.FileSize = st.st_size
        self.MTime = st.st_mtime  # Last modification time
        self.ATime = st.st_atime  # Last access time
        self.UID = getattr(st, "st_uid", None)
        self.Mode = st.st_mode
        # Placeholder for header data
        self.HeaderBytes = b""
        self.HeaderHex = ""

    def GetFileHeader(self):
        ''' Extract the first 20 bytes of the file header '''
        with open(self.FilePath, "rb") as f:
            self.HeaderBytes = f.read(20)
            # Hex representation (e.g., "89 50 4e 47 ...")
        hx = hexlify(self.HeaderBytes).decode("ascii")
        self.HeaderHex = " ".join(hx[i:i + 2] for i in range(0, len(hx), 2))

    def PrintFileDetails(self):
        ''' Print the metadata and print the hex representation of the header'''

        def _fmt_ts(ts):
            # Human-readable local time
            return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(ts))

        print("-" * 60)
        print(f"Path:        {self.FilePath}")
        print(f"Size (bytes): {self.FileSize}")
        print(f"Mode:        {oct(self.Mode)}")
        print(f"Owner UID:   {self.UID}")
        print(f"Accessed:    {_fmt_ts(self.ATime)}")
        print(f"Modified:    {_fmt_ts(self.MTime)}")
        print("Header (first 20 bytes, hex):")
        if self.HeaderHex:
            print(f"  {self.HeaderHex}")
        else:
            print("  <no header captured—call GetFileHeader() first or file is empty>")
        print("-" * 60)

if __name__ == "__main__":

    while True:
        # prompt user for directory path
        dirPath = input("Enter a Directory to Scan or Q to Quit: ")

        if not dirPath or dirPath.lower() == "q":
            break

        if not os.path.isdir(dirPath):
            print(f"Not a directory: {dirPath}")
            continue

        try:
            # Extract filenames from the directory path
            for name in os.listdir(dirPath):
                fullpath = os.path.join(dirPath, name)

                # Only process regular files
                if not os.path.isfile(fullpath):
                    continue

                try:
                    # Instantiate an object using the FileProcessor Class
                    fp = FileProcessor(fullpath)

                    # Invoke the methods
                    fp.GetFileHeader()
                    fp.PrintFileDetails()

                except (PermissionError, FileNotFoundError) as e:
                    print(f"Skipping {fullpath}: {e}")

        except PermissionError as e:
            print(f"Cannot list directory '{dirPath}': {e}")















