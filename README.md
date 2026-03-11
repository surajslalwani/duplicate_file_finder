# Duplicate File Finder

A simple Python tool that scans a directory and detects **duplicate files** based on their **MD5 hash**.

This project helps identify files that have identical content, even if they have **different filenames**. It is useful for cleaning up storage, removing redundant backups, or organizing large directories.

---

## Features

* Scans a directory for files
* Computes **MD5 hashes** for file content
* Detects duplicate files based on matching hashes
* Groups duplicate files together
* Displays duplicates in a dictionary format

---

## How It Works

1. The program scans a target directory.
2. Each file is opened in **binary mode**.
3. An **MD5 hash** is generated for the file.
4. Files with identical hashes are considered duplicates.
5. Duplicate groups are printed to the console.

Example workflow:

```
Scan directory
     ↓
Generate file hashes
     ↓
Compare hashes
     ↓
Group duplicates
```

---

## Project Structure

```
duplicate_file_finder/
│
├── main.py
├── README.md
└── example_folder/
```

* **main.py** – contains the duplicate detection logic
* **example_folder** – folder used to test the script

---

## Example

### Example Folder

```
example_folder/
    photo.jpg
    copy_photo.jpg
    document.pdf
    notes.txt
```

### Output

```
{
 'a1b2c3d4...': ['example_folder/photo.jpg', 'example_folder/copy_photo.jpg']
}
```

The dictionary key represents the **MD5 hash**, and the value contains the list of files with that same hash.

---

## Usage

1. Place files you want to test inside `example_folder`.

2. Run the script:

```
python main.py
```

3. The program will print any detected duplicate files.

---