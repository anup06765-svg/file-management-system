# Create your views here.
import os
import shutil

from django.shortcuts import render
from .forms import PathForm
from datetime import datetime
from django.shortcuts import render, redirect

def organize_files(path):

    pdf_files=[]
    text_files=[]
    images=[]
    miscs=[]
    others=[]

    logs=[]
    summary=[]

    for file in os.listdir(path):

        full_path=os.path.join(path,file)

        if not os.path.isdir(full_path):

            if file.endswith('.pdf'):
                pdf_files.append(file)

            elif file.endswith(('.jpg','.png','.jpeg')):
                images.append(file)

            elif file.endswith(
                ('.txt','.html','.c','.py','.docx')
            ):
                text_files.append(file)

            elif file.endswith(
                ('.mp4','.mkv','.mp3')
            ):
                miscs.append(file)

            else:
                others.append(file)

    folders = {
        "pdf_files": pdf_files,
        "text_files": text_files,
        "images": images,
        "miscs": miscs,
        "others": others
    }

    for folder in folders:
        os.makedirs(
            os.path.join(path,folder),
            exist_ok=True
        )

    for folder, files in folders.items():

        destination=os.path.join(path,folder)

        for file in files:

            source=os.path.join(path,file)

            shutil.move(source,destination)
            
            current_time=datetime.now().strftime("%d-%m-%Y %H:%M:%S")

            logs.append(f"[{current_time}] MOVED - {file}")

            current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

            logs.append(f"[{current_time}] Process Completed")

    summary.append(f"PDF Files : {len(pdf_files)}")
    summary.append(f"Text Files : {len(text_files)}")
    summary.append(f"Images : {len(images)}")
    summary.append(f"Media Files : {len(miscs)}")
    summary.append(f"Others : {len(others)}")

    total_files,total_size=get_folder_size(path)

    summary.append(f"Total Files : {total_files}")
    summary.append(f"Total Size : {total_size} MB")

    return logs, summary

def index(request):

    logs=[]
    summary=[]
    success_message=""
    dark_mode = request.session.get(
        "dark_mode",
        False
    )

    if request.method=="POST":

        form=PathForm(request.POST)

        if form.is_valid():

            path=form.cleaned_data["path"]

            try:
                logs, summary = organize_files(path)
                success_message="✓ Files Organized Successfully"
            except Exception as e:
                logs=[str(e)]

    else:
        form=PathForm()

    return render(
        request,
        'organizer/index.html',
        {
            'form':form,
            'logs':logs,
            'summary': summary,
            'success_message':success_message,
            'dark_mode':dark_mode
        }
    )

def restore(request):

    logs = []
    summary = []

    if request.method == "POST":

        path = request.POST.get("path")

        try:
            logs, summary = restore_files(path)
        except Exception as e:
            logs = [str(e)]

    return render(
        request,
        'organizer/index.html',
        {
            'form': PathForm(),
            'logs': logs,
            'summary': summary,
            'dark_mode': request.session.get("dark_mode", False)
        }
    )

def restore_files(path):

    folders = [
        "pdf_files",
        "text_files",
        "images",
        "miscs",
        "others"
    ]

    logs = []
    summary = []
    restored_count = 0
    removed_folders = 0

    start_time = datetime.now().strftime(
        "%H:%M:%S"
    )

    logs.append(
        f"[{start_time}] Started Restore"
    )

    for folder in folders:

        folder_path = os.path.join(path, folder)

        if os.path.exists(folder_path):

            for file in os.listdir(folder_path):

                source = os.path.join(
                    folder_path,
                    file
                )

                destination = os.path.join(
                    path,
                    file
                )

                shutil.move(
                    source,
                    destination
                )

                restored_count += 1

    restore_time = datetime.now().strftime(
        "%H:%M:%S"
    )

    logs.append(
        f"[{restore_time}] {restored_count} files restored"
    )

    for folder in folders:

        folder_path = os.path.join(
            path,
            folder
        )

        if (
            os.path.exists(folder_path)
            and
            not os.listdir(folder_path)
        ):

            os.rmdir(folder_path)

            removed_folders += 1

    delete_time = datetime.now().strftime(
        "%H:%M:%S"
    )

    logs.append(
        f"[{delete_time}] Empty folders deleted"
    )

    logs.append(
        f"[{delete_time}] Restore Completed"
    )

    summary = [

        "Restore Status : Success",

        f"Files Restored : {restored_count}",

        f"Folders Removed : {removed_folders}"

    ]

    return logs, summary

def get_folder_size(path):

    total_size = 0
    total_files = 0

    for root, dirs, files in os.walk(path):

        for file in files:

            file_path = os.path.join(root, file)

            total_size += os.path.getsize(file_path)

            total_files += 1

    return total_files, round(total_size/(1024*1024),2)

def toggle_dark_mode(request):

    current = request.session.get("dark_mode", False)

    request.session["dark_mode"] = not current

    return redirect("home")