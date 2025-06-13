import pandas as pd
import tkinter as tk
from tkinter import messagebox
import random
import csv
import os
from datetime import datetime

# Excelファイルのパス
excel_path = r'C:\exzam\questions.xlsx'
# 結果保存用CSVファイルのパス
results_csv = r'C:\exzam\quiz_results.csv'

# Excelファイルからデータを読み込む（最大5問）
#df = pd.read_excel(excel_path, engine='openpyxl').head(12)


# Excelファイルからデータを読み込んでランダムに並び替え（最大5問）
df = pd.read_excel(excel_path, engine='openpyxl').sample(frac=1).head(5)


# ダークモードの色設定
BG_COLOR = "#2e2e2e"
FG_COLOR = "#ffffff"
BTN_BG = "#444444"
BTN_FG = "#ffffff"
CORRECT_COLOR = "#00ff88"
WRONG_COLOR = "#ff5555"

class QuizApp:
    def __init__(self, master, questions_df):
        self.master = master
        self.master.title("クイズタイムショック")
        self.master.geometry("600x500")
        self.master.resizable(False, False)
        self.master.configure(bg=BG_COLOR)

        self.questions = questions_df
        self.index = 0
        self.score = 0
        self.buttons = []
        self.result_label = None
        self.username = ""
        self.usercode = ""
        self.create_name_input()

    def create_name_input(self):
        self.name_frame = tk.Frame(self.master, bg=BG_COLOR)
        self.name_frame.pack(pady=40)

        tk.Label(self.name_frame, text="名　　前：", font=("meiryo", 14), bg=BG_COLOR, fg=FG_COLOR).grid(row=0, column=0, padx=10, pady=10)
        self.name_entry = tk.Entry(self.name_frame, font=("meiryo", 14), width=30, bg=BTN_BG, fg=FG_COLOR, insertbackground=FG_COLOR)
        self.name_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.name_frame, text="社員コード：", font=("meiryo", 14), bg=BG_COLOR, fg=FG_COLOR).grid(row=1, column=0, padx=10, pady=10)
        self.code_entry = tk.Entry(self.name_frame, font=("meiryo", 14), width=30, bg=BTN_BG, fg=FG_COLOR, insertbackground=FG_COLOR)
        self.code_entry.grid(row=1, column=1, padx=10, pady=10)

        tk.Button(self.name_frame, text="開始", font=("meiryo", 14), bg=BTN_BG, fg=BTN_FG, command=self.start_quiz).grid(row=2, column=0, columnspan=2, pady=20)

    def start_quiz(self):
        self.username = self.name_entry.get().strip()
        self.usercode = self.code_entry.get().strip()

        if not self.username or not self.usercode:
            messagebox.showwarning("警告", "名前と社員コードを入力してください。")
            return
        if not self.usercode.isdigit() or len(self.usercode) != 7:
            messagebox.showwarning("警告", "社員コードは7桁の数字で入力してください。")
            return

        self.name_frame.destroy()
        self.create_widgets()

    def create_widgets(self):
        self.meta_label = tk.Label(self.master, text="", font=("meiryo", 11), fg="#cccccc", bg=BG_COLOR)
        self.meta_label.pack(pady=(10, 0))

        self.question_label = tk.Label(self.master, text="", font=("meiryo", 14), wraplength=500, justify="left", bg=BG_COLOR, fg=FG_COLOR)
        self.question_label.pack(pady=10)

        self.button_frame = tk.Frame(self.master, bg=BG_COLOR)
        self.button_frame.pack(pady=10)

        self.result_label = tk.Label(self.master, text="", font=("meiryo", 20), bg=BG_COLOR)
        self.result_label.pack(pady=10)

        self.load_question()

    def load_question(self):
        self.result_label.config(text="")

        if self.index >= len(self.questions):
            percentage = round((self.score / len(self.questions)) * 100, 1)
            percentage_str = f"{percentage}％"
            messagebox.showinfo("結果", f"{self.username}さんのクイズ終了！\n正解数: {self.score}/{len(self.questions)}（正答率: {percentage_str}）")
            self.save_result(percentage_str)
            self.master.destroy()
            return

        row = self.questions.iloc[self.index]
        category = row.get('カテゴリー', '不明')
        author = row.get('出題者', '不明')
        self.meta_label.config(text=f"カテゴリー: {category}　|　出題者: {author}")
        self.question_label.config(text=f"{self.index + 1}問目: {row['問題文']}")

        for btn in self.buttons:
            btn.destroy()
        self.buttons.clear()

        original_choices = {label: row[f'選択肢{label}'] for label in ['A', 'B', 'C', 'D']}
        correct_label = row.get('正解')
        correct_text = original_choices.get(correct_label)
        if correct_text is None:
            messagebox.showerror("エラー", "正解の選択肢が不正です。")
            self.master.destroy()
            return

        shuffled_choices = list(original_choices.values())
        random.shuffle(shuffled_choices)

        self.correct = ['A', 'B', 'C', 'D'][shuffled_choices.index(correct_text)]

        for i, choice in enumerate(shuffled_choices):
            label = chr(ord('A') + i)
            btn = tk.Button(self.button_frame, text=f"{label}: {choice}", font=("meiryo", 12),
                            width=40, bg=BTN_BG, fg=BTN_FG, activebackground="#666666",
                            command=lambda l=label: self.check_answer(l))
            btn.pack(fill='x', padx=20, pady=5)
            self.buttons.append(btn)

    def check_answer(self, selected_label):
        for btn in self.buttons:
            btn.config(state=tk.DISABLED)

        if selected_label == self.correct:
            self.score += 1
            self.result_label.config(text="◯ 正解！", fg=CORRECT_COLOR)
        else:
            self.result_label.config(text="✕ 不正解", fg=WRONG_COLOR)
            correct_index = ord(self.correct) - ord('A')
            self.buttons[correct_index].config(bg=CORRECT_COLOR)

        self.index += 1
        self.master.after(1500, self.load_question)

    def save_result(self, percentage_str):
        header = ['社員コード', '名前', '正解数', '出題数', '正答率（％）', '試験日']
        data = [self.usercode, self.username, self.score, len(self.questions), percentage_str, datetime.now().strftime('%Y-%m-%d')]
        file_exists = os.path.isfile(results_csv)

        with open(results_csv, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(header)
            writer.writerow(data)

# アプリの起動
root = tk.Tk()
app = QuizApp(root, df)
root.mainloop()
