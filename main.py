"""SmartSchedule application entry point."""

import customtkinter as ctk

# Configure the appearance
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Create the application window
app = ctk.CTk()

app.title("SmartSchedule")
app.geometry("600x400")

# Create a label
hello = ctk.CTkLabel(
    app,
    text="Hello World!",
    font=("Arial", 30, "bold")
)

hello.pack(expand=True)

# Display the window
app.mainloop()
