import customtkinter as ctk

class ProfessionalAIManager:
    def __init__(self, root):
        self.root = root
        
        # System settings for a modern look
        ctk.set_appearance_mode("dark")  
        ctk.set_default_color_theme("blue")

        # Set widget size and position
        self.root.geometry("450x65+150+150")
        self.root.attributes('-topmost', True)
        self.root.overrideredirect(True) # Removes default window borders

        # Variables for dragging the frameless window
        self.last_click_x = 0
        self.last_click_y = 0

        # Create a main frame with rounded corners
        self.main_frame = ctk.CTkFrame(self.root, corner_radius=15, fg_color="#1e1e1e", border_width=1, border_color="#333333")
        self.main_frame.pack(fill="both", expand=True, padx=2, pady=2)

        # Status Indicator (Green for ready)
        self.status_indicator = ctk.CTkLabel(self.main_frame, text="🟢", width=20, font=("Arial", 14))
        self.status_indicator.pack(side="left", padx=(15, 5))

        # Modern Entry Field with a placeholder
        self.entry = ctk.CTkEntry(
            self.main_frame, 
            placeholder_text="Command your laptop...",
            width=280, 
            height=35,
            corner_radius=8,
            border_width=0,
            fg_color="#2b2b2b",
            text_color="white",
            font=("Segoe UI", 13)
        )
        self.entry.pack(side="left", padx=5, pady=15)
        self.entry.bind("<Return>", self.execute_command)

        # A sleek execute button
        self.run_btn = ctk.CTkButton(
            self.main_frame, 
            text="Run", 
            width=60, 
            height=35, 
            corner_radius=8,
            font=("Segoe UI", 12, "bold"),
            command=self.execute_command
        )
        self.run_btn.pack(side="left", padx=5)

        # A minimalist close button
        self.close_btn = ctk.CTkButton(
            self.main_frame, 
            text="✕", 
            width=35, 
            height=35, 
            corner_radius=8, 
            fg_color="transparent", 
            hover_color="#ff4c4c",
            text_color="#888888",
            font=("Arial", 16),
            command=self.root.destroy
        )
        self.close_btn.pack(side="right", padx=(5, 15))

        # Bind mouse events to the main frame for dragging
        self.main_frame.bind('<Button-1>', self.save_last_click_pos)
        self.main_frame.bind('<B1-Motion>', self.drag_widget)
        self.status_indicator.bind('<Button-1>', self.save_last_click_pos)
        self.status_indicator.bind('<B1-Motion>', self.drag_widget)

    def save_last_click_pos(self, event):
        self.last_click_x = event.x
        self.last_click_y = event.y

    def drag_widget(self, event):
        x = event.x_root - self.last_click_x
        y = event.y_root - self.last_click_y
        self.root.geometry(f"+{x}+{y}")

    def execute_command(self, event=None):
        command = self.entry.get()
        if command.strip() == "":
            return
            
        # Change status to "Working" (Yellow)
        self.status_indicator.configure(text="🟡")
        self.root.update()
        
        print(f"Executing: {command}") # Will be replaced by AI logic
        
        # Reset text box and status back to "Ready" (Green)
        self.entry.delete(0, "end")
        self.status_indicator.configure(text="🟢")

if __name__ == "__main__":
    root = ctk.CTk()
    app = ProfessionalAIManager(root)
    root.mainloop()