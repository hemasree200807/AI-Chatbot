import tkinter as tk
from tkinter import scrolledtext
import threading
import ollama
import time

# Chat history variable
chat_history = []

# ---------------- AI CHAT LOGIC ----------------

def get_bot_response(user_message):
    global chat_history
    
    # Strict English instruction set panrom
    if len(chat_history) == 0:
        chat_history.append({
            'role': 'system', 
            'content': 'You are a helpful AI Assistant. Always reply strictly in English. Do not use Hindi, Tamil, or any other language unless explicitly asked by the user.'
        })
    
    chat_history.append({'role': 'user', 'content': user_message})
    
    try:
        response = ollama.chat(
            model='llama3.2:1b',
            messages=chat_history
        )
        
        bot_reply = response['message']['content']
        chat_history.append({'role': 'assistant', 'content': bot_reply})
        return bot_reply
        
    except Exception as e:
        return f"Error: {e}\nOllama App run aaguthannu check pannikonga!"


# ---------------- DUAL-SIDE CHAT DISPLAY LOGIC ----------------

def send_message():
    user_text = entry_box.get().strip()
    if not user_text:
        return

    entry_box.delete(0, tk.END)
    
    # --- 1. USER MESSAGE (RIGHT SIDE ALIGN) ---
    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, "\n") 
    chat_display.insert(tk.END, f"💬 You\n{user_text}\n", "user_msg")
    chat_display.config(state=tk.DISABLED)
    chat_display.see(tk.END)
    
    send_btn.config(state=tk.DISABLED)
    
    # Thinking indicator (Left side)
    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, "\n🤖 Bot is typing... ⏳\n", "loading_style")
    chat_display.config(state=tk.DISABLED)
    chat_display.see(tk.END)
    
    def task():
        reply = get_bot_response(user_text)
        
        # Remove typing indicator line
        chat_display.config(state=tk.NORMAL)
        chat_display.delete("end-2c linestart", "end-1c")
        
        # --- 2. BOT MESSAGE (LEFT SIDE ALIGN) ---
        chat_display.insert(tk.END, "🤖 BOT\n", "bot_header")
        
        # Smooth Typewriter Effect for Bot
        for char in reply:
            chat_display.insert(tk.END, char, "bot_msg")
            chat_display.update()
            chat_display.see(tk.END)
            time.sleep(0.01)
            
        chat_display.insert(tk.END, "\n")
        chat_display.config(state=tk.DISABLED)
        
        send_btn.config(state=tk.NORMAL)

    threading.Thread(target=task).start()

def clear_chat():
    global chat_history
    chat_history = []
    chat_display.config(state=tk.NORMAL)
    chat_display.delete(1.0, tk.END)
    chat_display.config(state=tk.DISABLED)


# ---------------- PREMIUM WHATSAPP-STYLE UI DESIGN ----------------

window = tk.Tk()
window.title("🤖 BOT CHATTING")
window.geometry("850x750")
# Background color mathiyachu (Deep Dark Slate Navy Blue)
window.configure(bg="#0a0f1d") 

# Heading 
title = tk.Label(
    window,
    text="🤖 BOT CHATTING",
    font=("Segoe UI", 24, "bold"),
    fg="#00f2fe", 
    bg="#0a0f1d"
)
title.pack(pady=15)

# Main Chat Dashboard Display Box
chat_display = scrolledtext.ScrolledText(
    window,
    width=90,
    height=25,
    bg="#111827", # WhatsApp Dark Mode chat wallpaper style color
    fg="#e6edf3",
    insertbackground="white",
    font=("Segoe UI", 11),
    bd=0,
    padx=20,
    pady=20,
    wrap=tk.WORD
)
chat_display.pack(pady=10, fill=tk.BOTH, expand=True, padx=35)

# --- WHATSAPP DUAL-SIDE ALIGNMENT TAGS ---
# User Message: Right align, Neon Cyan text color look
chat_display.tag_config("user_msg", justify="right", foreground="#00f2fe", font=("Segoe UI", 12, "bold"))

# Bot Message: Left align, Neon Green Header, White content text
chat_display.tag_config("bot_header", justify="left", foreground="#39ff14", font=("Segoe UI", 11, "bold"))
chat_display.tag_config("bot_msg", justify="left", foreground="#ffffff", font=("Segoe UI", 11))

# Loading Indicator style
chat_display.tag_config("loading_style", justify="left", foreground="#8b949e", font=("Segoe UI", 10, "italic"))

# Display text box lock
chat_display.config(state=tk.DISABLED)

# Bottom Input Layout Panel
input_frame = tk.Frame(window, bg="#0a0f1d")
input_frame.pack(pady=15, fill=tk.X, padx=35)

# Entry Message Box
entry_box = tk.Entry(
    input_frame,
    font=("Segoe UI", 13),
    bg="#1f2937",
    fg="white",
    insertbackground="white",
    bd=0,
    highlightthickness=1,
    highlightbackground="#374151",
    highlightcolor="#00f2fe"
)
entry_box.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=10, padx=(0, 12))
entry_box.bind("<Return>", lambda event: send_message()) 
entry_box.focus()

# Neon Style Send Button
send_btn = tk.Button(
    input_frame,
    text="Send ⚡",
    font=("Segoe UI", 11, "bold"),
    bg="#00f2fe",
    fg="#0a0f1d",
    activebackground="#39ff14",
    activeforeground="#0a0f1d",
    bd=0,
    cursor="hand2",
    padx=25,
    command=send_message
)
send_btn.pack(side=tk.LEFT, ipady=6)

# Clear History Button
clear_btn = tk.Button(
    window,
    text="Clear Chat 🗑️",
    font=("Segoe UI", 9, "bold"),
    bg="#1f2937",
    fg="#8b949e",
    activebackground="#da3637",
    activeforeground="white",
    bd=0,
    cursor="hand2",
    padx=12,
    command=clear_chat
)
clear_btn.pack(pady=(0, 15))

# (STARTUP LOG MESSAGE REMOVED)

window.mainloop()