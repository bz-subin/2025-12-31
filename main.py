from datetime import datetime #데이트타임 불러오기
import tkinter as tk #틴커 불러오기
root = tk.Tk() #루트에 틴커 넣기
root.title("새창") #루트에 이름 붙임

#캔버스는 캔버스 기본 설정
canvas = tk.Canvas(root, width=800, height=600, bg="white")

#캔버스 화면에 붙이기
canvas.pack()

# 시간 불러오기(정밀하게)
now = datetime.now()

# 시/분/초만 골라서 변수에 넣을래
# strftime은 String Format Time의 약자입니다.(시간을 문자열 포맷으로 바꾼다는 뜻)
timestamp = now.strftime("%H:%M:%S")

# 캔버스에서 글자 꺼내서 조건에 맞게 출력하겠다.
canvas.create_text(400, 300, text=timestamp, font=("Arial", 24), fill="black")

#루트에서 after 꺼낼래 - 1000밀리세컨드 후 timestamp를 한 번 실행하겠다
root.after(1000,timestamp)
canvas.create_text(400, 300, text=timestamp, font=("Arial", 24), fill="black")

root.mainloop()






# if == timestamp