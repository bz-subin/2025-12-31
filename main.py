from datetime import datetime #데이트타임 불러오기
import tkinter as tk #틴커 불러오기
root = tk.Tk() #루트에 틴커 넣기
root.title("새창") #루트에 이름 붙임

#캔버스는 캔버스 기본 설정
canvas = tk.Canvas(root, width=800, height=600, bg="white")

#캔버스 화면에 붙이기
canvas.pack()

# 캔버스에서 글자 꺼내서 조건에 맞게 출력하겠다.
def clock() :
#루트에서 after 꺼낼래 - 1000밀리세컨드 후 timestamp를 한 번 실행하겠다
    canvas.delete("all")
#데이터 타임의 지금부분을 정밀하게 꺼내서 시/분/초만 골라서 timestamp에 넣을래
    timestamp = datetime.now().strftime("%H:%M:%S")
    canvas.create_text(400, 300, text=timestamp, font=("Arial", 24), fill="black")
    root.after(1000, show_clock) 
show_clock()

root.mainloop()






# if == timestamp