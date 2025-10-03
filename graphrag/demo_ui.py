# This file will contain the UI components for the interactive demo.

import tkinter as tk
from tkinter import ttk

class DemoUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Marketing Intelligence Demo")

        # Main frame
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Create Notebook for tabs
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(pady=10, expand=True, fill=tk.BOTH)

        # Create Dashboard Tab
        self.dashboard_tab = ttk.Frame(self.notebook)
        self.visual_explorer_tab = ttk.Frame(self.notebook)
        self.chat_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.dashboard_tab, text="Trend Dashboard")
        self.notebook.add(self.visual_explorer_tab, text="Visual Similarity Explorer")
        self.notebook.add(self.chat_tab, text="Chat Interface")

        self.create_dashboard()
        self.create_visual_explorer()
        self.create_chat_interface()

    def create_chat_interface(self):
        # Main frame for the chat interface
        chat_frame = ttk.Frame(self.chat_tab)
        chat_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

        # Conversation history
        self.conversation_history = tk.Text(chat_frame, state='disabled', wrap=tk.WORD, height=20)
        self.conversation_history.pack(pady=10, fill=tk.BOTH, expand=True)

        # Input frame
        input_frame = ttk.Frame(chat_frame)
        input_frame.pack(fill=tk.X)

        self.user_input = ttk.Entry(input_frame)
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.user_input.bind("<Return>", self.send_message)

        send_button = ttk.Button(input_frame, text="Send", command=self.send_message)
        send_button.pack(side=tk.RIGHT)

    def send_message(self, event=None):
        message = self.user_input.get()
        if message.strip():
            self.add_to_history(f"You: {message}")
            self.user_input.delete(0, tk.END)
            # Placeholder for bot response
            self.add_to_history("Bot: Thinking...")

    def add_to_history(self, message):
        self.conversation_history.config(state='normal')
        self.conversation_history.insert(tk.END, message + "\n")
        self.conversation_history.config(state='disabled')
        self.conversation_history.see(tk.END)

    def create_visual_explorer(self):
        # Main frame for the explorer
        explorer_frame = ttk.Frame(self.visual_explorer_tab)
        explorer_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

        # Left frame for the main image and controls
        left_frame = ttk.Frame(explorer_frame)
        left_frame.pack(side=tk.LEFT, padx=10, fill=tk.Y)

        ttk.Label(left_frame, text="Reference Image").pack(pady=5)
        self.main_image_canvas = tk.Canvas(left_frame, width=200, height=200, bg="lightgrey")
        self.main_image_canvas.pack()
        self.main_image_canvas.create_rectangle(10, 10, 190, 190, fill="blue") # Placeholder

        ttk.Button(left_frame, text="Load Image").pack(pady=10)

        # Right frame for the similar images
        right_frame = ttk.Frame(explorer_frame)
        right_frame.pack(side=tk.RIGHT, padx=10, fill=tk.BOTH, expand=True)
        
        ttk.Label(right_frame, text="Similar Images").pack(pady=5)

        similar_images_frame = ttk.Frame(right_frame)
        similar_images_frame.pack(fill=tk.BOTH, expand=True)

        for i in range(9):
            row, col = divmod(i, 3)
            canvas = tk.Canvas(similar_images_frame, width=100, height=100, bg="lightgrey")
            canvas.grid(row=row, column=col, padx=5, pady=5)
            canvas.create_rectangle(5, 5, 95, 95, fill="lightblue") # Placeholder

    def create_dashboard(self):
        # Timeline Visualization
        self.timeline_canvas = tk.Canvas(self.dashboard_tab, bg="white", height=300)
        self.timeline_canvas.pack(pady=20, padx=20, fill=tk.X)
        self.timeline_canvas.create_line(10, 150, 780, 150, arrow=tk.LAST)
        self.timeline_canvas.create_text(400, 10, text="Trend Timeline", font=("Arial", 16))

        # Placeholder trends
        trends = [("Trend A", 100), ("Trend B", 300), ("Trend C", 500), ("Trend D", 700)]
        for trend, pos in trends:
            self.timeline_canvas.create_oval(pos-5, 145, pos+5, 155, fill="blue")
            self.timeline_canvas.create_text(pos, 135, text=trend)

        # Sections for Trending Now and Emerging Soon
        sections_frame = ttk.Frame(self.dashboard_tab)
        sections_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        # Trending Now Section
        trending_now_frame = ttk.LabelFrame(sections_frame, text="Trending Now")
        trending_now_frame.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        trending_list = ["#ViralChallenge", "#NewMusic", "#MoviePremiere"]
        for item in trending_list:
            ttk.Label(trending_now_frame, text=item).pack(anchor="w")

        # Emerging Soon Section
        emerging_soon_frame = ttk.LabelFrame(sections_frame, text="Emerging Soon")
        emerging_soon_frame.pack(side=tk.RIGHT, padx=10, pady=10, fill=tk.BOTH, expand=True)

        emerging_list = ["#FutureTech", "#IndieGame", "#EcoFriendlyLiving"]
        for item in emerging_list:
            ttk.Label(emerging_soon_frame, text=item).pack(anchor="w")


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("800x600")
    app = DemoUI(root)
    root.mainloop()