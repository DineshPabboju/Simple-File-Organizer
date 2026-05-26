import os
import shutil
categories = {
    "png" : "image",
    "mp3" : "music",
    "mp4" : "video",
    "pdf" : "document"
    
}

folder = "test_folder"
items = os.listdir(folder)

print(items)

for item in items:
    file_type = item.split(".")[1]
    if file_type == "png":
        if not os.path.exists("Images"):
            os.mkdir("Images")
            source = f"test_folder/{item}"
            destination = "Images"
            if item not in os.listdir("Images"):
                shutil.move(source, destination)
    elif file_type == "mp4":
        if not os.path.exists("Videos"):
            os.mkdir("Videos")
            source = f"test_folder/{item}"
            destination = "Videos"
            if item not in os.listdir("Videos"):
                shutil.move(source, destination)
    elif file_type == "mp3":
        if not os.path.exists("Music"):
            os.mkdir("Music")
            source = f"test_folder/{item}"
            destination = "Music"
            if item not in os.listdir("Music"):
                shutil.move(source, destination)
    elif file_type == "pdf":
        if not os.path.exists("Documents"):
            os.mkdir("Documents")
            source = f"test_folder/{item}"
            destination = "Documents"
            if item not in os.listdir("Documents"):
                shutil.move(source, destination)
    else:
        if not os.path.exists("Other"):
            os.mkdir("Other")
            source = f"test_folder/{item}"
            destination = "Other"
            if item not in os.listdir("Other"):
                shutil.move(source, destination)