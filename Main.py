import yt_dlp
import tkinter as tk
from tkinter import messagebox
import imageio_ffmpeg

def warning():
    messagebox.showwarning("Error","Enter valid URL!!!")

def get__streams_info(link,path):
    setting={"format":"bv*+ba/b","merge_output_format":"mp4"}
    try:
        yl = yt_dlp.YoutubeDL(setting)
        info={}
        info = yl.extract_info(url=link,download=False)
        formats=[]
        for format in info.get("formats"):
            id=format.get("format_id")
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
        info_window.geometry("750x1000+250+400")
        streams="\n\n".join(formats) if formats else "No streams Found"
        label=tk.Label(info_window,text=streams)
        label.pack(padx=10,pady=10)
        tk.Label(text="Enter the ID of the Stream to be Dowloaded").pack(padx=10,pady=10)
        format_id=tk.Entry()
        format_id.pack(padx=10,pady=10)
        dowload_button=tk.Button(text="Download",command=lambda: dowload_video(format_id.get().strip(),link,path))
        dowload_button.pack(padx=10,pady=10)
        info_window.mainloop()
    except Exception as e:
        print(e)
        return 0







def dowload_video(id,url,path):
    print(id)
    print(type(id))
    setting={"format_id":id,"merge_output_format":"mp4","ffmpeg_location": imageio_ffmpeg.get_ffmpeg_exe}
    yl=yt_dlp.YoutubeDL(setting)
    yl.download(url_list=list(url))
    print("doweloed")









    

def main():
    def get_streams():
        url=entry.get().strip()
        print(url)
        if not url:
            warning()
            print("Empty")
            return 0
        path="D:\\Learning\\Youtube Dowloader\\Videos"
        streams=get__streams_info(link=url,path=path)
        if streams ==0:
            warning()
            print("Invalid")
            return 0
        dowload_video(streams,url,path)
 
    Window= tk.Tk()
    Window.title("Youtube Video Downloader")
    Window.geometry("400x300+100+50")
    label = tk.Label(text="Enter the URL")
    label.pack(padx=10, pady=10)
    entry=tk.Entry(width=40)
    entry.pack(padx=10,pady=10)
    button=tk.Button(text="Get Streams",command=get_streams)
    button.pack(padx=10,pady=10)
    Window.mainloop()

main()

