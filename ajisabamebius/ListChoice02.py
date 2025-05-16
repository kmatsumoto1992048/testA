import tkinter as tk
import tkinter.font as tkFont
import subprocess
import os

# カスタムダイアログクラスの定義
class CustomDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Let's go summer2")
        self.geometry("800x300")  # ダイアログのサイズを設定

        self.label = tk.Label(self, text="Let's go summer", font=("Meiryo", 15))
        self.label.pack(pady=10)

        self.entry_font = tkFont.Font(family="Helvetica", size=30)  # フォントサイズを設定
        self.entry = tk.Entry(self, width=40, font=self.entry_font)  # 幅とフォントサイズを設定
        self.entry.pack(pady=10)

        self.button_frame = tk.Frame(self)
        self.button_frame.pack(pady=10)

        self.ok_button = tk.Button(self.button_frame, text="OK", command=self.on_ok, font=("Helvetica", 14))
        self.ok_button.pack(side=tk.LEFT, padx=5)

        self.cancel_button = tk.Button(self.button_frame, text="Cancel", command=self.on_cancel, font=("Helvetica", 14))
        self.cancel_button.pack(side=tk.LEFT, padx=5)

        self.result = None

    def on_ok(self):
        self.result = self.entry.get()
        self.destroy()

    def on_cancel(self):
        self.result = None
        self.destroy()

# a.txtを指定して読み込む関数
def load_file():
    file_path = r'C:\test\a.txt'
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return

    listbox.delete(0, tk.END)

    for line in lines:
        listbox.insert(tk.END, line.strip())

# 選択したデータをb.txtに保存する関数
def save_selected_data():
    selected_items = listbox.curselection()
    if not selected_items:
        print("No items selected")
        return

    save_path = r'C:\Users\kmatsumoto\Documents\SAP\SAP GUI\Script\p.txt'
    try:
        with open(save_path, 'w') as file:
            for item in selected_items:
                file.write(listbox.get(item) + '\n')
    except Exception as e:
        print(f"Error saving file {save_path}: {e}")
        return

def run_script():
    script_path = r'C:\USER\kmatsumoto\ajisabamebius\sinchoWBS.py'
    if not os.path.exists(script_path):
        print(f"Script not found: {script_path}")
        return
    try:
        subprocess.Popen(["python", script_path])
    except Exception as e:
        print(f"Error running script {script_path}: {e}")
        return

def new_button_action():
    script_path = r'C:\Users\kmatsumoto\Desktop\フォルダショートカット\進捗率.vbs'
    try:
        subprocess.Popen(['wscript', script_path])
    except Exception as e:
        print(f"Error running script {script_path}: {e}")
        return
# 新しいアイテムを追加する関数
def add_item():
    dialog = CustomDialog(root)
    root.wait_window(dialog)
    if dialog.result:
        listbox.insert(tk.END, dialog.result)
        # 新しいアイテムを追加する関数
def add_item2():
    script_path = r'C:\USER\kmatsumoto\ajisabamebius\atxtOPEN.py'
    if not os.path.exists(script_path):
        print(f"Script not found: {script_path}")
        return
    try:
        subprocess.Popen(["python", script_path])
    except Exception as e:
        print(f"Error running script {script_path}: {e}")
        return
# GUIウィンドウの設定
root = tk.Tk()
root.title("Data Selector")

frame = tk.Frame(root)
frame.pack(pady=20)

listbox = tk.Listbox(frame, selectmode=tk.SINGLE, width=50, height=15, font=("Helvetica", 14))
listbox.pack(side=tk.LEFT, padx=10)

scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)
scrollbar.config(command=listbox.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y, expand=True)

listbox.config(yscrollcommand=scrollbar.set)

load_button = tk.Button(root, text="Load File", command=load_file, width=20, height=2)
load_button.pack(pady=5)

save_button = tk.Button(root, text="Save Selected Data", command=save_selected_data, width=20, height=2)
save_button.pack(pady=5)

run_button = tk.Button(root, text="Run Script", command=run_script, width=20, height=2)
run_button.pack(pady=5)

new_button = tk.Button(root, text="New Button", command=new_button_action, width=20, height=2)
new_button.pack(pady=5)

# 新しいアイテムを追加するボタン
add_button = tk.Button(root, text="Add Item", command=add_item, width=20, height=2)
add_button.pack(pady=5)

# 新しいアイテムを追加するボタン
add2_button = tk.Button(root, text="Add2 Item", command=add_item2, width=20, height=2)
add2_button.pack(pady=5)

close_button = tk.Button(root, text="Close", command=root.destroy, width=20, height=2)
close_button.pack(pady=5)

root.mainloop()
