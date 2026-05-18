"""
Depo ve Stok Yönetim Sistemi - main.py
========================================
Uygulamanın giriş noktası.

Çalıştırmak için:
    python main.py
"""

import tkinter as tk
from ui.gui import DepoUygulamasi


def main():
    root = tk.Tk()
    DepoUygulamasi(root)
    root.mainloop()


if __name__ == "__main__":
    main()
