import os 

def count_files():

    folder = input("Enter folder path: ").strip()

    if not os.path.exists(folder):
        print("Error: Folder doesn't exist!")
        return
    
    file_counts = {}

    for item in os.listdir(folder):
        full_path = os.path.join(folder,item)

        if os.path.isfile(full_path):
            if '.' in item: #name of the extension (after last dot(.))
                extension = item.split('.')[-1].lower()
            else:
                extension = "no_extension"

            file_counts[extension] = file_counts.get(extension,0)+1

    print(f"\n Folder: {folder}")
    print("="*30)

    for extension, count in file_counts.items():
        print(f"{extension}:{count} file(s)")

    print("="*30)
    total_files = sum(file_counts.values())
    print(f"Total: {total_files} files")

if __name__=="__main__":
    count_files()