import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import time

alarm_set = False
alarm_time = None
root = None

def update_time():
    """تحديث عرض الساعة كل ثانية"""
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    time_label.config(text=current_time)
    
    if alarm_set and alarm_time:
        current_hour_minute = now.strftime("%H:%M") 
        
        if current_hour_minute == alarm_time:
            messagebox.showinfo("🚨 منبه!", "حان الوقت! المنبه يرن الآن.")
            reset_alarm()
            
    root.after(1000, update_time)

def set_alarm():
    """ضبط وقت المنبه من مربعات الإدخال"""
    global alarm_set, alarm_time
    
    try:
        hour = hour_entry.get().zfill(2) # zfill يضيف صفر في البداية إذا كان الرقم أقل من 10
        minute = minute_entry.get().zfill(2)
        
        if not (0 <= int(hour) <= 23 and 0 <= int(minute) <= 59):
            messagebox.showerror("خطأ", "يرجى إدخال ساعات (0-23) ودقائق (0-59) صحيحة.")
            return

        alarm_time = f"{hour}:{minute}"
        alarm_set = True
        
        status_label.config(text=f"تم ضبط المنبه على: {alarm_time}", fg="green")
        
    except ValueError:
        messagebox.showerror("خطأ", "الرجاء إدخال أرقام صحيحة.")

def reset_alarm():
    """إعادة ضبط المنبه لإيقافه"""
    global alarm_set, alarm_time
    alarm_set = False
    alarm_time = None
    status_label.config(text="لم يتم ضبط منبه", fg="red")
    hour_entry.delete(0, tk.END)
    minute_entry.delete(0, tk.END)


root = tk.Tk()
root.title("⏰ منبه Tkinter")
root.geometry("400x300")
root.config(bg="#f0f0f0")

time_label = tk.Label(root, text="--:--:--", font=("Helvetica", 40, "bold"), fg="#333", bg="#f0f0f0")
time_label.pack(pady=20)

input_frame = tk.Frame(root, bg="#f0f0f0")
input_frame.pack(pady=10)

tk.Label(input_frame, text="الساعة (24h):", bg="#f0f0f0").pack(side=tk.LEFT, padx=5)
hour_entry = tk.Entry(input_frame, width=5, font=("Helvetica", 12))
hour_entry.pack(side=tk.LEFT, padx=5)

tk.Label(input_frame, text="الدقيقة:", bg="#f0f0f0").pack(side=tk.LEFT, padx=5)
minute_entry = tk.Entry(input_frame, width=5, font=("Helvetica", 12))
minute_entry.pack(side=tk.LEFT, padx=5)

button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=10)

set_button = tk.Button(button_frame, text="ضبط المنبه", command=set_alarm, 
                       bg="#4CAF50", fg="white", font=("Helvetica", 10, "bold"))
set_button.pack(side=tk.LEFT, padx=10)

reset_button = tk.Button(button_frame, text="إلغاء المنبه", command=reset_alarm, 
                         bg="#f44336", fg="white", font=("Helvetica", 10, "bold"))
reset_button.pack(side=tk.LEFT, padx=10)

status_label = tk.Label(root, text="لم يتم ضبط منبه", fg="red", font=("Helvetica", 10))
status_label.pack(pady=10)

update_time() 
root.mainloop()