import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk  # Pillowライブラリをインポート
from tkcalendar import Calendar  # tkcalendar をインポート
import subprocess
import os

def execute_code(script_name):
    try:
        script_path = os.path.join('C:/USER/kmatsumoto/ajisabamebius', script_name)
        subprocess.run(["python", script_path])
    except Exception as e:
        print(f"An error occurred: {e}")

def close_window():
    root.destroy()

def confirm_execution(script_name):
    if script_name == "startSAP.py":
        confirm = messagebox.askyesno("確認", f"{script_name}を実行しますか？") 
        if confirm:
            execute_code(script_name)
        else:
            print("実行をキャンセルしました。")
    else:
        execute_code(script_name)
        
def open_calendar():
    """カレンダーウィンドウを開く"""
    def select_date():
        selected_date = cal.get_date()
        date_label.config(text=f"選択した日付: {selected_date}")
        calendar_window.destroy()

    calendar_window = tk.Toplevel(root)
    calendar_window.title("カレンダー")

    # カレンダーのスタイルを設定
    cal = Calendar(calendar_window, selectmode='day', date_pattern='yyyy-mm-dd', font=("Arial", 14),
                   background='pink',         # 背景色をピンクに設定
                   foreground='black',        # 文字色
                   selectbackground='deeppink', # 選択時の背景色を濃いピンクに設定
                   selectforeground='white'   # 選択時の文字色
                  )
    cal.pack(pady=10, expand=True, fill='both')

    ttk.Button(calendar_window, text="日付を選択", command=select_date).pack(pady=5)



# Tkinterウィンドウを作成
root = tk.Tk()
root.title("bling-bang-bang-born")


# ttkテーマの適用
style = ttk.Style()
style.theme_use("clam")  # より現代的な外観のテーマ

# 選択した日付を表示するラベル
date_label = tk.Label(root, text="日付を選択してください", font=("Arial", 12))
date_label.grid(row=0, column=0, columnspan=3, pady=10)

# カレンダーを開くボタンを追加
calendar_button = ttk.Button(root, text="カレンダーを開く", command=open_calendar)
calendar_button.grid(row=1, column=0, columnspan=3, pady=10)



# 画像を読み込み、表示する処理を追加
try:
    # 画像01の設定
    image_path_01 = r'C:\Users\kmatsumoto\Downloads\01.jpg'  # 表示したい画像ファイルのパスを指定
    image_01 = Image.open(image_path_01)
    image_01 = image_01.resize((100, 100), Image.Resampling.LANCZOS)  # サイズ調整
    photo_01 = ImageTk.PhotoImage(image_01)
    
    # 画像01をTkinterウィジェットとしてラベルに設定
    label_01 = tk.Label(root, image=photo_01)
    label_01.image = photo_01  # 画像がガベージコレクションされないように保持
    label_01.grid(row=0, column=3, rowspan=5, padx=10, pady=10)  # 配置（位置は調整可能）

    # 画像02の設定
    image_path_02 = r'C:\Users\kmatsumoto\Downloads\02.jpg'  # 追加する画像ファイルのパスを指定
    image_02 = Image.open(image_path_02)
    image_02 = image_02.resize((100, 100), Image.Resampling.LANCZOS)  # サイズ調整
    photo_02 = ImageTk.PhotoImage(image_02)
    
    # 画像02をTkinterウィジェットとしてラベルに設定
    label_02 = tk.Label(root, image=photo_02)
    label_02.image = photo_02  # 画像がガベージコレクションされないように保持
    label_02.grid(row=0, column=4, rowspan=5, padx=10, pady=10)  # 配置（位置は調整可能）

except Exception as e:
    print(f"画像の読み込み中にエラーが発生しました: {e}")

button_mapping = {
    "SAP起動": "loginSAP.py",
    "SAP集計": "startSAP.py",
    "EXL全閉": "closeEXL.py",
    "JS速報": "jsCOPY.py", 
    "copySEV": "copySEVER2.py", 
    "bakupDAY": "bakDAY.py", 
    #"JS速報": "jsCOPY.py", 
    "物件SARCH": "ListUP.py", 
    "uriageLIST": "uriageLIST.py", 
    #"進捗WBS": "sinchoWBS.py", 
    "実行WBS": "jokyWBS.py", 
    "期間SET": "ListPRO.py", 
    "uriage": "uriagePRO.py", 
    "見積SARCH": "mitsumoriget2023.py", 
    "見積計算": "mitsumoriget2023.py", 
    "RECOVER1": "recover.py", 
    "期間SET": "ListPRO.py", 
    #"物件SARCH": "ListUP.py", 
    "進捗WBS": "sinchoWBS.py", 
    "生産計画": "SESANPLAN.py", 
    "業務報告": "gyomuFLD.py", 
    "EXLopen": "excelOPEN.py", 
    "783": "Script783.py", 
    "仕様変印刷": "urihenSAP.py", 
    "WSmoni": "WBSmoni.py", 
    #"uriage": "uriagePRO.py", 
    #"uriageLIST": "uriageLIST.py", 
    "choiceLIST": "ListChoice02.py", 
    "ms345h": "hms345z4.py",   
    "HKT": "20250529test.py", 
    "赤い彗星": "20250608TEST.py", 
    "結合SAP": "ketsuSAP.py",   
    "deskTOP": "deskTOP.py", 
    "modomodo": "modomodo.py", 
    "A列車で行こう": "atxtOPEN.py",   
    "BUreport": "B-report.py", 
    "Lisitea": "tesRISITEA.py", 
    "外部購入品": "kounyuLIST.py",   
    "納品受領書": "nouhinJY.py", 
    "syukin": "syukin.py", 
    "taikin": "taikin.py", 
    "収支明細": "syusimeisaiWBS.py", 
}




# ボタンの配置
row = 4
col = 0
for button_text, script_name in button_mapping.items():
    unique_style_name = f"{button_text.replace(' ', '_')}.TButton"
    button_style = ttk.Style()
    button_style.configure(unique_style_name,
                           font=("Arial", 12),
                           padding=10,
                           relief="flat",
                           foreground="#ffffff")
    if button_text == "SAP起動":
        button_style.configure(unique_style_name, background="#ff5733")
    elif button_text == "SAP集計":
        button_style.configure(unique_style_name, background="#27ae60")
    elif button_text == "実行WBS":
        button_style.configure(unique_style_name, background="#ff5733")
    elif button_text == "WSmoni":
        button_style.configure(unique_style_name, background="#ff5733")
    elif button_text == "modomodo":
        button_style.configure(unique_style_name, background="#6b6b6b")
    elif button_text == "BUreport":
        button_style.configure(unique_style_name, background="#27ae60")
    elif button_text == "ms345h":
        button_style.configure(unique_style_name, background="#27ae60")   
            
        
    else:
        button_style.configure(unique_style_name, background="#3498db")
    
    
    button = ttk.Button(root, text=button_text, command=lambda name=script_name: confirm_execution(name), style=unique_style_name)
    button.grid(row=row, column=col, padx=10, pady=10)
    
    col += 1
    if col > 2:
        col = 0
        row += 1

# "閉じる" ボタンを追加し、ウィンドウを閉じることができるようにします。
close_button = ttk.Button(root, text="閉じる", command=close_window)
close_button.grid(row=row, column=0, columnspan=3, pady=10)

# イベントループを開始
root.mainloop()
