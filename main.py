import os
import shutil

path = input("Enter the folder path: ").strip().strip('"')

if not os.path.isdir(path):
    print("Invalid folder path!")
else:
    categories = {
        "PDFs": [".pdf"],
        "Word Documents": [".doc", ".docx"],
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
        "ZIP Files": [".zip"],
        "Others": []
    }

    for filename in os.listdir(path):
        source = os.path.join(path, filename)


        if not os.path.isfile(source):
            continue

        extension = os.path.splitext(filename)[1].lower()

        category = "Others"
        for folder, extensions in categories.items():
            if extension in extensions:
                category = folder
                break

        destination_folder = os.path.join(path, category)
        os.makedirs(destination_folder, exist_ok=True)

        destination = os.path.join(destination_folder, filename)


        if os.path.exists(destination):
            print("Skipped duplicate:", filename)
            continue

        shutil.move(source, destination)
        print("Moved:", filename, "->", category)

    print("File organization completed!")