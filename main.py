from datetime import datetime #데이트타임 불러오기
import tkinter as tk #틴커 불러오기
root = tk.Tk() #루트에 틴커 넣기
root.title("새창") #루트에 이름 붙임
#캔버스는 캔버스 기본 설정
canvas = tk.Canvas(root, width=800, height=600, bg="white")
canvas.pack()

now = datetime.now()
timestamp = now.strftime('%Y-%m-%d %H:%M:%S')

canvas.create_text(400, 300, text=timestamp, font=("Arial", 24), fill="black")

root.after(1000,timestamp)
canvas.create_text(400, 300, text=timestamp, font=("Arial", 24), fill="black")

root.mainloop()






# if == timestamp