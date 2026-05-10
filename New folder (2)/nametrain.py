import os
folder_path = 'dataset/images/train'
prefix ="dog"

files= os.listdir(folder_path)
files.sort()

count = 1
for file in files:
    old_path = os.path.join(folder_path, file)
    
    if file.lower().endswith(("jpg", "jpeg", "png")):
        new_name = f"{prefix}_{count}.jpg"
        new_path = os.path.join(folder_path, new_name)
        os.rename(old_path, new_path)
        print(f"{file} -> {new_name}")
        count += 1