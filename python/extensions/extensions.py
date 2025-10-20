# prompt user for a file's name
fname = input("File name: ").strip().lower()

#Give the file extension

if fname.endswith(".gif"):
            extension = fname.replace(fname, "image/gif")
            print(extension)
elif fname.endswith(".jpeg"):
            extension = fname.replace(fname, "image/jpeg")
            print(extension)
elif fname.endswith(".jpg"):
            extension = fname.replace(fname, "image/jpeg")
            print(extension)
elif fname.endswith(".png"):
            extension = fname.replace(fname, "image/png")
            print(extension)
elif fname.endswith(".pdf"):
            extension = fname.replace(fname, "application/pdf")
            print(extension)
elif fname.endswith(".txt"):
            extension = fname.replace(fname, "text/plain")
            print(extension)
elif fname.endswith(".zip"):
            extension = fname.replace(fname, "application/zip")
            print(extension)
else:
    print("application/octet-stream")
