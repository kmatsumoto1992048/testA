import tkinter as tk
from tkinter import messagebox
import subprocess
import shutil

def execute_process():
    try:
        # ネットワークドライブをマウント
        subprocess.run(f'net use {drive_letter} {network_path}', shell=True)

        # ファイルコピー
        source_file_1 = r'C:\Users\kmatsumoto\Documents\SAP\SAP GUI\h.XLSX'  # コピー元のファイルパス
        source_file_2 = r'C:\Users\kmatsumoto\Documents\SAP\SAP GUI\z4.XLSX'  # 追加するファイルのパス
        source_file_3 = r'C:\Users\kmatsumoto\Documents\SAP\SAP GUI\ms3.XLSX'  # 追加するファイルのパス
        source_file_4 = r'C:\Users\kmatsumoto\Documents\SAP\SAP GUI\ms4.XLSX'  # 追加するファイルのパス
        source_file_5 = r'C:\Users\kmatsumoto\Documents\SAP\SAP GUI\ms5.XLSX'  # 追加するファイルのパス
        
        destination_file_1 = drive_letter + r'\h.XLSX'  # コピー先のパス
        destination_file_2 = drive_letter + r'\z4.XLSX'  # 追加するファイルのコピー先のパス
        destination_file_3 = drive_letter + r'\ms3.XLSX'  # コピー先のパス
        destination_file_4 = drive_letter + r'\ms4.XLSX'  # 追加するファイルのコピー先のパス
        destination_file_5 = drive_letter + r'\ms5.XLSX'  # 追加するファイルのコピー先のパス


        shutil.copy(source_file_1, destination_file_1)
        shutil.copy(source_file_2, destination_file_2)  # 追加するファイルのコピー
        shutil.copy(source_file_3, destination_file_3)
        shutil.copy(source_file_4, destination_file_4)  # 追加するファイルのコピー
        shutil.copy(source_file_5, destination_file_5)  # 追加するファイルのコピー
        
    except Exception as e:
        messagebox.showerror("エラー", f'エラーが発生しました: {str(e)}')

    finally:
        # ネットワークドライブのアンマウント
        subprocess.run(f'net use {drive_letter} /delete', shell=True)
        label.config(text="処理が完了しましたyo！")
        root.after(1000, root.destroy)  # 5秒後にウィンドウを自動的に閉じる

# Tkinterウィンドウの作成
root = tk.Tk()
root.title("処理完了!頑張ろう！")

# ウィンドウサイズを指定
root.geometry("400x200")

# ネットワークドライブの設定
network_path = r'\\192.168.4.84\gijyutsu\物件管理表SS部製作'  # ネットワークドライブのパス
drive_letter = 'Z:'  # マウントするローカルのドライブレター

# ラベルを作成して配置
label = tk.Label(root, text="")
label.pack(padx=10, pady=10)

# プログラム起動時に処理を実行
execute_process()

# Tkinterメインループ
root.mainloop()
