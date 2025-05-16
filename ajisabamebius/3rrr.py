import tkinter as tk
from tkinter import ttk, messagebox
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

# Tkinterウィンドウを作成
root = tk.Tk()
root.title("必殺仕事人")

# ttkテーマの適用
style = ttk.Style()
style.theme_use("clam")  # より現代的な外観のテーマ

# # ボタンのスタイル設定
# style.configure("TButton",
#                 font=("Arial", 12),
#                 padding=10,
#                 relief="flat",  # ボタンの枠線をなくす
#                 background="#3498db",  # ボタンの背景色
#                 foreground="#ffffff"  # ボタンのテキスト色
#                 )

# コード実行関数へのボタンのマッピング
button_mapping = {
    "SAP起動": "loginSAP.py",
    "SAP集計": "startSAP.py",
    "EXL全閉": "closeEXL.py",
    "copySEV": "copySEVER.py", 
    "bakupDAY": "bakDAY.py", 
    "JS速報": "jsCOPY.py", 
    "進捗WBS": "sinchoWBS.py", 
    # "進捗SAP": "sinchoSAP.py", 
    "実行WBS": "jokyWBS.py", 
    # "実行SAP": "jokySAP.py", 
    "見積SARCH": "mitsumoriget2023.py", 
    "見積計算": "mitsumoriget2023.py", 
    "RECOVER1": "recover.py", 
    "期間SET": "ListPRO.py", 
    "物件SARCH": "ListUP.py", 
    "RECOVER2": "recover.py", 
    "期間SET2": "ListPRO.py", 
    "EXLopen": "excelOPEN.py", 
}


# ボタンの配置
# row = 0
# col = 0
# for button_text, script_name in button_mapping.items():
#     button = ttk.Button(root, text=button_text, command=lambda name=script_name: execute_code(name))
#     button.grid(row=row, column=col, padx=10, pady=10)
#     col += 1
#     if col > 2:
#         col = 0
#         row += 1

# ボタンの配置とスタイル設定
row = 0
col = 0
for button_text, script_name in button_mapping.items():
    # 各ボタンにユニークなスタイル名を生成
    unique_style_name = f"{button_text.replace(' ', '_')}.TButton"
    
    # ボタンスタイルの作成
    button_style = ttk.Style()
    button_style.configure(unique_style_name,
                           font=("Arial", 12),
                           padding=10,
                           relief="flat",  # ボタンの枠線をなくす
                           foreground="#ffffff")  # ボタンのデフォルトのテキスト色
    
    # ボタンごとに異なる背景色を設定
    if button_text == "SAP起動":
        button_style.configure(unique_style_name, background="#ff5733")  # オレンジ色
    elif button_text == "SAP集計":
        button_style.configure(unique_style_name, background="#27ae60")  # グリーン色
    elif button_text == "実行WBS":
        button_style.configure(unique_style_name, background="#ff5733")  # オレンジ色
    # 他のボタンに対する条件分岐を追加
    else:
        button_style.configure(unique_style_name, background="#3498db")  # デフォルトの青色
    
    # ボタンの作成と配置、スタイルの適用
    button = ttk.Button(root, text=button_text, command=lambda name=script_name: execute_code(name), style=unique_style_name)
    button.grid(row=row, column=col, padx=10, pady=10)
    
    col += 1
    if col > 2:
        col = 0
        row += 1
        
# ボタンを追加してウィンドウを閉じる
close_button = ttk.Button(root, text="閉じる", command=close_window)
close_button.grid(row=row, column=0, columnspan=3, pady=10)  # columnspan=2 to make it span two columns


# イベントループを開始
root.mainloop()
