from inspector import Inspector

Inspector = Inspector()
directory = Inspector.getDirectory()
files_with_errors = Inspector.fetchFilesWithError(directory)

for file in files_with_errors:
    print(file)
    

