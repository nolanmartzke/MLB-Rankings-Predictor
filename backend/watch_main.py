import subprocess
import time
import os

def update_csv():
    # Run your main.py to update the CSV
    subprocess.run(["python", "main.py"], check=True)

def start_uvicorn():
    # Start uvicorn with reload disabled
    return subprocess.Popen(["uvicorn", "api:app", "--host", "127.0.0.1", "--port", "8000"])

def watch_main_file(file_path="main.py"):
    last_modified = os.path.getmtime(file_path)
    return last_modified

if __name__ == "__main__":
    uvicorn_proc = start_uvicorn()
    try:
        main_last_mod = watch_main_file()
        while True:
            time.sleep(1)
            current_mod = os.path.getmtime("main.py")
            if current_mod != main_last_mod:
                print("[INFO] Detected change in main.py. Updating CSV...")
                update_csv()
                print("[INFO] CSV updated!")
                main_last_mod = current_mod
    except KeyboardInterrupt:
        print("[INFO] Shutting down...")
        uvicorn_proc.terminate()
        uvicorn_proc.wait()