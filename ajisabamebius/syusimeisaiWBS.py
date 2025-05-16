import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess

file_path = r'C:\Users\kmatsumoto\Documents\SAP\SAP GUI\wbsTXT\sm.txt'
script_path = r'C:\Users\kmatsumoto\Desktop\フォルダショートカット\収支明細.vbs'
another_script_path = r'C:\Users\kmatsumoto\Desktop\フォルダショートカット\機材手配一覧.vbs'  # 別のスクリプトのパス

def load_file():
    try:
        with open(file_path, 'r') as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())
    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")

def save_file():
    with open(file_path, 'w') as file:
        file.write(text.get(1.0, tk.END))

def execute_script():
    try:
        subprocess.run(['wscript', script_path], check=True)
        messagebox.showinfo("Info", "スクリプトが実行されました！")
    except subprocess.CalledProcessError as e:
        messagebox.showerror("Error", f"スクリプトの実行に失敗しました: {e}")

def execute_another_script():
    try:
        subprocess.run(['wscript', another_script_path], check=True)
        messagebox.showinfo("Info", "別のスクリプトが実行されました！")
    except subprocess.CalledProcessError as e:
        messagebox.showerror("Error", f"別のスクリプトの実行に失敗しました: {e}")

root = tk.Tk()
root.title("Text Editor")

# ウィンドウサイズを固定
root.geometry('800x600')
root.resizable(False, False)

text = tk.Text(root, wrap='word', font=('Arial', 50))
text.grid(row=0, column=0, columnspan=5, sticky='nsew')

load_button = tk.Button(root, text="Load", command=load_file, width=10, height=2)
load_button.grid(row=1, column=0, padx=5, pady=5)

save_button = tk.Button(root, text="Save", command=save_file, width=10, height=2)
save_button.grid(row=1, column=1, padx=5, pady=5)

execute_button = tk.Button(root, text="収支明細", command=execute_script, width=10, height=2)
execute_button.grid(row=1, column=2, padx=5, pady=5)

another_execute_button = tk.Button(root, text="機材手配", command=execute_another_script, width=10, height=2)
another_execute_button.grid(row=1, column=3, padx=5, pady=5)

close_button = tk.Button(root, text="Close", command=root.destroy, width=10, height=2)
close_button.grid(row=1, column=4, padx=5, pady=5)

# 行と列の重みを設定
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)
root.grid_columnconfigure(3, weight=1)
root.grid_columnconfigure(4, weight=1)

root.mainloop()
import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess

file_path = r'C:\Users\kmatsumoto\Documents\SAP\SAP GUI\wbsTXT\sm.txt'
script_path = r'C:\Users\kmatsumoto\Desktop\フォルダショートカット\収支明細.vbs'
another_script_path = r'C:\Users\kmatsumoto\Desktop\フォルダショートカット\機材手配一覧.vbs'  # 別のスクリプトのパス

def load_file():
    try:
        with open(file_path, 'r') as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())
    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")

def save_file():
    with open(file_path, 'w') as file:
        file.write(text.get(1.0, tk.END))

def execute_script():
    try:
        subprocess.run(['wscript', script_path], check=True)
        messagebox.showinfo("Info", "スクリプトが実行されました！")
    except subprocess.CalledProcessError as e:
        messagebox.showerror("Error", f"スクリプトの実行に失敗しました: {e}")

def execute_another_script():
    try:
        subprocess.run(['wscript', another_script_path], check=True)
        messagebox.showinfo("Info", "別のスクリプトが実行されました！")
    except subprocess.CalledProcessError as e:
        messagebox.showerror("Error", f"別のスクリプトの実行に失敗しました: {e}")

root = tk.Tk()
root.title("Text Editor")

# ウィンドウサイズを固定
root.geometry('800x600')
root.resizable(False, False)

text = tk.Text(root, wrap='word', font=('Arial', 50))
text.grid(row=0, column=0, columnspan=5, sticky='nsew')

load_button = tk.Button(root, text="Load", command=load_file, width=10, height=2)
load_button.grid(row=1, column=0, padx=5, pady=5)

save_button = tk.Button(root, text="Save", command=save_file, width=10, height=2)
save_button.grid(row=1, column=1, padx=5, pady=5)

execute_button = tk.Button(root, text="収支明細", command=execute_script, width=10, height=2)
execute_button.grid(row=1, column=2, padx=5, pady=5)

another_execute_button = tk.Button(root, text="機材手配", command=execute_another_script, width=10, height=2)
another_execute_button.grid(row=1, column=3, padx=5, pady=5)

close_button = tk.Button(root, text="Close", command=root.destroy, width=10, height=2)
close_button.grid(row=1, column=4, padx=5, pady=5)

# 行と列の重みを設定
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)
root.grid_columnconfigure(3, weight=1)
root.grid_columnconfigure(4, weight=1)

root.mainloop()
