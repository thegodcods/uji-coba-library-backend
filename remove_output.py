import os

# Menghapus semua file dalam folder "output_test"
folder_path = "output_test"
for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)
    if os.path.isfile(file_path):
        os.remove(file_path)