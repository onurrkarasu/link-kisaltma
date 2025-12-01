import customtkinter as ctk
import pyshorteners
import tkinter as tk
from tkinter import messagebox

# Configuration
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class LinkShortenerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Link Kısaltıcı")
        self.geometry("500x350")
        self.resizable(False, False)

        # Grid layout configuration
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 1, 2, 3, 4), weight=1)

        # Title Label
        self.title_label = ctk.CTkLabel(self, text="Link Kısaltıcı", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Input Entry
        self.url_entry = ctk.CTkEntry(self, placeholder_text="Uzun linki buraya yapıştırın...", width=400, height=40)
        self.url_entry.grid(row=1, column=0, padx=20, pady=10)

        # Shorten Button
        self.shorten_button = ctk.CTkButton(self, text="Kısalt", command=self.shorten_url, width=200, height=40)
        self.shorten_button.grid(row=2, column=0, padx=20, pady=10)

        # Result Entry (Read-only)
        self.result_entry = ctk.CTkEntry(self, placeholder_text="Kısa link burada görünecek", width=400, height=40)
        self.result_entry.grid(row=3, column=0, padx=20, pady=10)
        self.result_entry.configure(state="readonly")

        # Copy Button
        self.copy_button = ctk.CTkButton(self, text="Kopyala", command=self.copy_to_clipboard, width=200, height=40, fg_color="gray")
        self.copy_button.grid(row=4, column=0, padx=20, pady=(10, 20))
        self.copy_button.configure(state="disabled")

    def shorten_url(self):
        long_url = self.url_entry.get()
        
        if not long_url:
            messagebox.showwarning("Uyarı", "Lütfen bir link girin!")
            return

        try:
            # Show loading state (optional, but good UX)
            self.shorten_button.configure(text="Kısaltılıyor...", state="disabled")
            self.update()

            # Shorten using TinyURL
            s = pyshorteners.Shortener()
            short_url = s.tinyurl.short(long_url)

            # Update result
            self.result_entry.configure(state="normal")
            self.result_entry.delete(0, "end")
            self.result_entry.insert(0, short_url)
            self.result_entry.configure(state="readonly")

            # Enable copy button
            self.copy_button.configure(state="normal", fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"])
            
        except Exception as e:
            messagebox.showerror("Hata", f"Link kısaltılamadı:\n{str(e)}")
        finally:
            self.shorten_button.configure(text="Kısalt", state="normal")

    def copy_to_clipboard(self):
        short_url = self.result_entry.get()
        if short_url:
            self.clipboard_clear()
            self.clipboard_append(short_url)
            self.update() # Keep clipboard content after window closes logic (though not strictly needed here)
            messagebox.showinfo("Başarılı", "Link kopyalandı!")

if __name__ == "__main__":
    app = LinkShortenerApp()
    app.mainloop()
