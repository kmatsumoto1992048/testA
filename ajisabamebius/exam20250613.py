import pandas as pd
import tkinter as tk
from tkinter import messagebox
import random

# Excelファイルのパス
excel_path = r'C:\exzam\questions.xlsx'

# Excelファイルからデータを読み込む（最大3問）
df = pd.read_excel(excel_path, engine='openpyxl').head(3)

# GUIの作成
class QuizApp:
    def __init__(self, master, questions_df):
        self.master = master
        self.master.title("可変選択肢クイズ")
        self.questions = questions_df
        self.index = 0
        self.score = 0
        self.buttons = []
        self.result_label = None
        self.create_widgets()

    def create_widgets(self):
        self.question_label = tk.Label(self.master, text="", font=("Arial", 14), wraplength=400, justify="left")
        self.question_label.pack(pady=10)

        self.button_frame = tk.Frame(self.master)
        self.button_frame.pack(pady=10)

        self.result_label = tk.Label(self.master, text="", font=("Arial", 20))
        self.result_label.pack(pady=10)

        self.load_question()

    def load_question(self):
        self.result_label.config(text="")

        if self.index >= len(self.questions):
            messagebox.showinfo("結果", f"クイズ終了！正解数: {self.score}/{len(self.questions)}")
            self.master.quit()
            return

        row = self.questions.iloc[self.index]
        self.question_label.config(text=f"{self.index + 1}問目: {row['問題文']}")

        for btn in self.buttons:
            btn.destroy()
        self.buttons.clear()

        original_choices = {label: row[f'選択肢{label}'] for label in ['A', 'B', 'C', 'D']}
        correct_text = original_choices[row['正解']]

        shuffled_choices = list(original_choices.values())
        random.shuffle(shuffled_choices)

        self.correct = ['A', 'B', 'C', 'D'][shuffled_choices.index(correct_text)]

        for i, choice in enumerate(shuffled_choices):
            label = chr(ord('A') + i)
            btn = tk.Button(self.button_frame, text=f"{label}: {choice}", font=("Arial", 12),
                            command=lambda l=label: self.check_answer(l))
            btn.pack(fill='x', padx=20, pady=5)
            self.buttons.append(btn)

    def check_answer(self, selected_label):
        for btn in self.buttons:
            btn.config(state=tk.DISABLED)

        if selected_label == self.correct:
            self.score += 1
            self.result_label.config(text="◯ 正解！", fg="green")
        else:
            self.result_label.config(text="✕ 不正解", fg="red")

        self.index += 1
        # 1.5秒後に次の問題を自動表示
        self.master.after(1500, self.load_question)

# アプリの起動
root = tk.Tk()
app = QuizApp(root, df)
root.mainloop()
