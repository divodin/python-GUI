import tkinter as tk
from tkinter import ttk, messagebox

class DasboardDokter:
    def __init__(self, root):
        self.root = root
        self.root.title("Klinik Sehat Dashboard")
        self.root.geometry("1920x1080")
        self.root.minsize(720, 650)
        self.root.configure(bg="#CBDCFF")