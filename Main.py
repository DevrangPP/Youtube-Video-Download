import yt_dlp
import tkinter as tk
from tkinter import messagebox,filedialog
from tkinter.scrolledtext import ScrolledText
import imageio_ffmpeg
import os,sys

def warning():
    messagebox.showerror("Error","Enter valid URL!!!")

def get__streams_info(link):
    setting={"format":"bv*+ba/b","merge_output_format":"mp4"}
    try:
        yl = yt_dlp.YoutubeDL(setting)
        info={}
        info = yl.extract_info(url=link,download=False)
        formats=[]
        id_list=[]
        for format in info.get("formats"):
            id=format.get("format_id")
            id_list.append(id)
            ext=format.get("ext")
            res=format.get("resolution") or "audio only"
            size=format.get("filesize")
            f="ID:'{}' ext:'{}' Resolution:'{}' Size:'{}'".format(id,ext,res,size)
            if "None" not in f:
                formats.append(f)
        for format in formats:
            print(format)

        info_window=tk.Tk()
        info_window.title("Available Streams")
        info_window.geometry("700x700+500+80")
        if sys.platform.startswith("win"):
            info_window.iconbitmap("icon.ico")
        else:
            icon =tk.PhotoImage("icon.png")
            info_window.iconphoto(True,icon)
        streams="\n\n".join(formats) if formats else "No streams Found"
        frame=tk.Frame(info_window,padx=10,pady=10)
        frame.pack(fill="both",expand=True)
        scroll_frame=ScrolledText(frame)
        scroll_frame.pack(fill="both",expand=True)
        scroll_frame.insert("1.0",streams)
        scroll_frame.config(state="disabled")
        tk.Label(text="Enter the ID of the Stream to be Dowloaded").pack(padx=10,pady=10)
        format_id=tk.Entry()
        format_id.pack(padx=10,pady=10)
        tk.Button(text="Download",command=lambda: dowload_video(format_id.get().strip(),link,id_list)).pack(padx=10,pady=10)
        info_window.mainloop()
    except Exception as e:
        print(e)
        return 0

def dowload_video(id,url,id_list):
    if id not in id_list:
        messagebox.showerror("Error","Enter a Valid ID")
        print("Enter Valid ID")
        return 0
    f=tk.StringVar()
    folder=filedialog.askdirectory(title="Select the Location")
    if folder:
        f.set(folder)
    path=f.get()
    print(id)
    print(type(id))
    setting={"format":f"{id}+bestaudio/video","merge_output_format":"mp4","ffmpeg_location": imageio_ffmpeg.get_ffmpeg_exe(),"outtmpl": str(os.path.join(str(path), "%(title)s.%(ext)s"))}
    yl=yt_dlp.YoutubeDL(setting)
    yl.download(url_list=[url])
    messagebox.showinfo("Status","Video Downloaded Succesfully")

def main():
    def get_streams():
        url=entry.get().strip()
        print(url)
        if not url:
            warning()
            print("Empty")
            return 0
        streams=get__streams_info(link=url)
        if streams ==0:
            warning()
            print("Invalid")
            return 0
        dowload_video(streams,url)

    Window= tk.Tk()
    Window.title("Youtube Video Downloader")
    Window.geometry("400x300+100+50")
    if sys.platform.startswith("win"):
        Window.iconbitmap("icon.ico")
    else:
        icon =tk.PhotoImage("icon.png")
        Window.iconphoto(True,icon)
    label = tk.Label(text="Enter the URL")
    label.pack(padx=10, pady=10)
    entry=tk.Entry(width=40)
    entry.pack(padx=10,pady=10)
    button=tk.Button(text="Get Streams",command=get_streams)
    button.pack(padx=10,pady=10)
    Window.mainloop()

main()

