import argparse
import sys
from pathlib import Path

class Inspector:
    def __init__(self) -> None:
        self.directory = self.getDirectoryFromCL()

    def getDirectoryFromCL(self) -> str:
        if len(sys.argv) < 2:
                print("ERROR: No directory provided")
                exit(1)

        parser = argparse.ArgumentParser()
        parser.add_argument("directory")
        user_args = parser.parse_args()

        return user_args.directory
    
    def fetchFilesWithError(self, directory: str):
        files_with_erorr = set()
        files = self.getAllPythonFiles(directory)

        for file in files:
            f = file.read_text()
            if "self" not in f:
                files_with_erorr.add(file)
            
        return files_with_erorr
    
    def getAllPythonFiles(self, directory: str):
        directoryObj = Path(directory)
        files = set()

        for file in directoryObj.glob("*.py"): #this returns all files that have the same pattern
            files.add(file)
        
        return files

    def getDirectory(self):
        return self.directory

    def setDirectory(self, directory: str) -> None:
        self.directory = directory
    

