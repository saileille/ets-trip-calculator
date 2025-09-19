"""Start page."""
import tkinter as tk
import tkinter.ttk as ttk

class StartPage(ttk.Frame):
    """Start page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)
        label_welcome = ttk.Label(self, text="Welcome")
        label_welcome.pack()
        label_moreinfo = ttk.Label(self, text="Choose action from the top menu...")
        label_moreinfo.pack()
