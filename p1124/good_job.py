import tkinter as tk

root = tk.Tk()
root.title("오늘의 알림")

# 창 크기와 위치 설정 (가로x세로+X좌표+Y좌표)
root.geometry("400x180+760+380")
root.configure(bg="#0f172a")
root.attributes("-topmost", True)  # 다른 창들 위에 표시

title_label = tk.Label(
    root,
    text="오늘도 수고했다. ✨",
    font=("Malgun Gothic", 20, "bold"),
    fg="#ffffff",
    bg="#0f172a",
)
title_label.pack(expand=True, pady=(24, 6))

sub_label = tk.Label(
    root,
    text="재한아, 오늘도 수고했다. \
          내일은 더 알차고 건강한 내가 되자.",
    font=("Malgun Gothic", 11),
    fg="#cbd5e1",
    bg="#0f172a",
)
sub_label.pack(pady=(0, 14))

btn = tk.Button(
    root,
    text="확인",
    font=("Malgun Gothic", 11, "bold"),
    bg="#2563eb",
    fg="#ffffff",
    activebackground="#1d4ed8",
    activeforeground="#ffffff",
    relief="flat",
    padx=20,
    pady=6,
    cursor="hand2",
    command=root.destroy,
)
btn.pack(pady=(0, 20))

root.mainloop()