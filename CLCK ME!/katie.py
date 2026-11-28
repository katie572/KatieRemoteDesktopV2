
import tkinter as tk
from tkinter import messagebox
import subprocess
import webbrowser
import platform

OWNER = "katie572"

BG = "#0B1120"
PANEL = "#151F33"
BLUE = "#3478F6"
WHITE = "#F1F5F9"
MUTED = "#94A3B8"
GREEN = "#22C55E"

root = tk.Tk()
root.title("Katie Remote Desktop V2")
root.geometry("900x650")
root.minsize(780, 580)
root.configure(bg=BG)

def open_link(url):
    webbrowser.open(url)

def open_quick_assist():
    if platform.system() != "Windows":
        messagebox.showerror(
            "Not supported",
            "Quick Assist is available on Windows."
        )
        return

    try:
        subprocess.Popen(["quickassist"])
    except FileNotFoundError:
        messagebox.showinfo(
            "Quick Assist",
            "Search for Quick Assist in the Windows Start menu."
        )

def open_chrome_support():
    open_link("https://remotedesktop.google.com/support")

def open_teamviewer():
    open_link("https://www.teamviewer.com/en/download/")

def open_android():
    open_link("https://www.teamviewer.com/en/download/android/")

def open_ios():
    open_link("https://www.teamviewer.com/en/download/ios/")

def show_about():
    messagebox.showinfo(
        "About Katie Remote Desktop",
        "Katie Remote Desktop V2\n\n"
        "Owner: katie572\n"
        "Version: 2.0\n"
        "Platform: Windows\n\n"
        "Permission-based remote support dashboard."
    )

def make_button(parent, text, command):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", 11, "bold"),
        bg=BLUE,
        fg=WHITE,
        activebackground="#245CC5",
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        padx=15,
        pady=12
    )

# HEADER
header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=30, pady=(25, 10))

tk.Label(
    header,
    text="KATIE REMOTE DESKTOP",
    font=("Segoe UI", 23, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w")

tk.Label(
    header,
    text="V2.0  |  Remote Support Dashboard",
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=BG
).pack(anchor="w", pady=5)

# OWNER PANEL
owner = tk.Frame(root, bg=PANEL)
owner.pack(fill="x", padx=30, pady=12)

tk.Label(
    owner,
    text="PROGRAM OWNER",
    font=("Segoe UI", 9, "bold"),
    fg=MUTED,
    bg=PANEL
).pack(anchor="w", padx=20, pady=(15, 3))

tk.Label(
    owner,
    text=OWNER,
    font=("Segoe UI", 17, "bold"),
    fg=GREEN,
    bg=PANEL
).pack(anchor="w", padx=20, pady=(0, 15))

# DEVICE SECTION
tk.Label(
    root,
    text="Choose a device to support",
    font=("Segoe UI", 17, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w", padx=30, pady=(20, 10))

container = tk.Frame(root, bg=BG)
container.pack(fill="both", expand=True, padx=30)


def make_card(title, description, button_text, command):
    card = tk.Frame(
        container,
        bg=PANEL,
        highlightthickness=1,
        highlightbackground="#293750"
    )
    card.pack(fill="x", pady=5)

    content = tk.Frame(card, bg=PANEL)
    content.pack(fill="x", padx=15, pady=10)

    left = tk.Frame(content, bg=PANEL)
    left.pack(side="left", fill="x", expand=True)

    tk.Label(
        left,
        text=title,
        font=("Segoe UI", 12, "bold"),
        fg=WHITE,
        bg=PANEL
    ).pack(anchor="w")

    tk.Label(
        left,
        text=description,
        font=("Segoe UI", 9),
        fg=MUTED,
        bg=PANEL,
        wraplength=600,
        justify="left"
    ).pack(anchor="w", pady=4)

    make_button(
        content, button_text, command
    ).pack(side="right", padx=5)


make_card(
    "01  Windows Computer Support",
    "Open Microsoft Quick Assist. The other computer must "
    "enter the session code and approve the connection.",
    "OPEN QUICK ASSIST",
    open_quick_assist
)

make_card(
    "02  Computer-to-Computer Support",
    "Open Google Chrome Remote Desktop support. "
    "The other user generates and approves a temporary code.",
    "OPEN CHROME REMOTE SUPPORT",
    open_chrome_support
)

make_card(
    "03  Android Phone Support",
    "Open the official TeamViewer Android download page. "
    "The phone owner must approve the support session.",
    "ANDROID SUPPORT",
    open_android
)

make_card(
    "04  iPhone / iPad Support",
    "Open the official TeamViewer iOS download page "
    "for compatible support features.",
    "IOS SUPPORT",
    open_ios
)

# FOOTER
footer = tk.Frame(root, bg=BG)
footer.pack(fill="x", padx=30, pady=15)

tk.Label(
    footer,
    text="Secure sessions • User permission required",
    font=("Segoe UI", 9),
    fg=GREEN,
    bg=BG
).pack(side="left")

tk.Button(
    footer,
    text="ABOUT",
    command=show_about,
    bg=PANEL,
    fg=WHITE,
    relief="flat",
    padx=15,
    pady=7
).pack(side="right")

tk.Label(
    root,
    text="Created by katie572",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=BG
).pack(pady=(0, 12))

root.mainloop()