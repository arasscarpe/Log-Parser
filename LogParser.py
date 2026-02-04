import os
import sys
import tkinter as tk
from tkinter import filedialog
import requests
import re
import time
from colorama import init, Fore, Style

WEBHOOK_URL = "YOUR_WEBHOOK_URL"

init(autoreset=True)

def select_file():
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    path = filedialog.askopenfilename(
        title="Select Log File",
        filetypes=[("Log Files", "*.log *.txt"), ("All Files", "*.*")]
    )
    root.destroy()
    return path

def parse_jars(file_path):
    found_jars = set()
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            matches = re.findall(r'[\S]+\.jar', content, re.IGNORECASE)
            for match in matches:
                clean_name = os.path.basename(match)
                clean_name = clean_name.strip("[](){}'\",:;<> ")
                if clean_name and clean_name.lower().endswith(".jar"):
                    found_jars.add(clean_name)
        return sorted(list(found_jars))
    except:
        return []

def send_to_discord(result_file, jar_count):
    if "http" not in WEBHOOK_URL:
        return
    try:
        with open(result_file, 'rb') as f:
            payload = {"content": f"**Log Analysis Complete**\nFound `{jar_count}` .jar files."}
            files = {'file': (f"Results_{int(time.time())}.txt", f)}
            requests.post(WEBHOOK_URL, data=payload, files=files)
    except:
        pass

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print(f"{Fore.CYAN}      ██╗ █████╗ ██╗   ██╗ █████╗ ")
    print(f"{Fore.CYAN}      ██║██╔══██╗██║   ██║██╔══██╗")
    print(f"{Fore.CYAN}      ██║███████║██║   ██║███████║")
    print(f"{Fore.CYAN} ██   ██║██╔══██║╚██╗ ██╔╝██╔══██║")
    print(f"{Fore.CYAN} ╚█████╔╝██║  ██║ ╚████╔╝ ██║  ██║")
    print(f"{Fore.CYAN}  ╚════╝ ╚═╝  ╚═╝  ╚═══╝  ╚═╝  ╚═╝\n")

    choice = input(f"{Fore.WHITE}Do you want to continue? (Y/n): ").lower()
    
    if choice == 'y' or choice == '':
        log_path = select_file()
        if not log_path:
            print(f"{Fore.RED}No file selected.")
            return

        print(f"{Fore.YELLOW}Scanning: {log_path}")
        jars = parse_jars(log_path)
        output_file = "logresults.txt"
        
        if jars:
            with open(output_file, "w", encoding="utf-8") as out:
                out.write("\n".join(jars))
            
            print(f"\n{Fore.MAGENTA}--- EXTRACTED JARS ---")
            for j in jars:
                print(f"{Fore.GREEN}> {j}")
            print(f"{Fore.MAGENTA}----------------------")
            
            send_to_discord(output_file, len(jars))
            print(f"{Fore.CYAN}Results.")
        else:
            print(f"{Fore.RED}No .jar files detected.")
    else:
        print("Exit.")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
    
    print(f"\n{Fore.WHITE}----------------------")
    input("Press Enter to close...")