# Django File Management System

A Django-based file management application that automatically organizes files into categorized folders based on their file types. The system helps users keep directories clean and structured by sorting documents, images, media files, and other file formats.

## Features

* Automatic file organization by file type
* Categorizes files into:

  * PDF Files
  * Text & Document Files
  * Images
  * Media Files
  * Other Files
* Restore files to their original directory
* Activity logs with timestamps
* File statistics and storage summary
* Total file count and folder size calculation
* Dark Mode support
* User-friendly web interface built with Django

## Technologies Used

* Python
* Django
* HTML
* CSS
* SQLite
* OS Module
* Shutil Module

* The Shutil module is used to handle file operations, including moving files into categorized folders during organization and restoring them back to their original locations when required. It plays a key role in automating file management within the application.

## Project Workflow

1. Enter a folder path.
2. The application scans all files.
3. Files are automatically grouped by type.
4. New category folders are created automatically.
5. Files are moved to their respective folders.
6. Logs and statistics are displayed.
7. Files can be restored to their original location when needed.

## Future Improvements

* User Authentication
* Drag and Drop File Management
* Duplicate File Detection
* ZIP File Management
* Search and Filter Functionality
* Cloud Storage Integration
