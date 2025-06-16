import pandas as pd
import tkinter as tk
from tkinter import messagebox
import random
import csv
import os
from datetime import datetime

# === 設定 ===

EXCEL_PATH = r'C:\exzam\questions.xlsx'
RESULTS_CSV = r'C:\exzam\quiz_results.csv'
QUESTION_START = 28
QUESTION_END = 33
NUM_QUESTIONS = 5
CATEGORY_FILTER = '*'  # '*' ならすべてのカテゴリーを対象
TEST_MODE = True       # True にすると名前と社員コードの入力をスキップ　　false

# === ダークモードの色設定 ===
BG_COLOR = "#2e2e2e"
FG_COLOR = "#ffffff"
BTN_BG = "#444444"
BTN_FG = "#ffffff"
CORRECT_COLOR = "#00ff88"
WRONG_COLOR = "#ff5555"

# === Excel読み込みとフィルタリング ===
try:
    df_all = pd.read_excel(EXCEL_PATH, engine='openpyxl')
    df_filtered = df_all[
        (df_all['問題番号'] >= QUESTION_START) &
        (df_all['問題番号'] <= QUESTION_END)
    ]
    if CATEGORY_FILTER != '*':
        df_filtered = df_filtered[df_filtered['カテゴリー'] == CATEGORY_FILTER]
    df = df_filtered.sample(n=min(NUM_QUESTIONS, len(df_filtered)))
except Exception as e:
    print(f"Excelファイルの読み込みに失敗しました: {e}")
    exit()

class QuizApp:
    def __init__(self, master, questions_df):
        self.master = master
        self.master.title("実力試験問題")
        self.master.geometry("600x500")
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
        if TEST_MODE:
            self.username = "テストユーザー"
            self.usercode = "0000000"
            self.create_widgets()
            return

        self.name_frame = tk.Frame(self.master, bg=BG_COLOR)
        self.name_frame.pack(pady=40)

        tk.Label(self.name_frame, text="名前：", font=("meiryo", 14), bg=BG_COLOR, fg=FG_COLOR).grid(row=0, column=0, padx=10, pady=10)
        self.name_entry = tk.Entry(self.name_frame, font=("meiryo", 14), width=30, bg=BTN_BG, fg=FG_COLOR)
        self.name_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.name_frame, text="社員コード：", font=("meiryo", 14), bg=BG_COLOR, fg=FG_COLOR).grid(row=1, column=0, padx=10, pady=10)
        self.code_entry = tk.Entry(self.name_frame, font=("meiryo", 14), width=30, bg=BTN_BG, fg=FG_COLOR)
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
        question_number = row.get('問題番号', self.index + 1)
        self.question_label.config(text=f"{question_number}問目: {row['問題文']}")

        for btn in self.buttons:
            btn.destroy()
        self.buttons.clear()

        original_choices = {label: row.get(f'選択肢{label}', '') for label in ['A', 'B', 'C', 'D']}
        correct_label = str(row.get('正解')).strip()
        correct_text = original_choices.get(correct_label)

        if not correct_label or correct_label not in original_choices or not correct_text:
            messagebox.showerror("エラー", f"正解の選択肢が不正です（{correct_label}）。")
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
        file_exists = os.path.isfile(RESULTS_CSV)

        with open(RESULTS_CSV, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(header)
            writer.writerow(data)

# アプリ起動
root = tk.Tk()
app = QuizApp(root, df)
root.mainloop()

