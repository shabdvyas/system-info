"""System Info Tool — by Shabd Vyas."""
import os, platform, shutil

def show():
    print("OS:", platform.system(), platform.release())
    print("Machine:", platform.machine())
    print("Processor:", platform.processor() or "Unknown")
    print("Python:", platform.python_version())
    total, used, free = shutil.disk_usage("/")
    print(f"Disk: {total // 2**30} GB total, {free // 2**30} GB free")
    print("CPU cores:", os.cpu_count())

if __name__ == "__main__":
    show()
