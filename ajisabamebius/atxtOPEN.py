import os

# 指定するフォルダのパス
folder_path = "C:/test"
file_name = "a.txt"
# フォルダとファイル名を結合してフルパスを作成
file_path = os.path.join(folder_path, file_name)

# メモ帳でテキストファイルを開く
try:
    if os.path.exists(file_path):
        os.system(f'notepad.exe "{file_path}"')
    else:
        print(f"ファイルが見つかりませんよ: {file_path}")
except Exception as e:
    print(f"エラーが発生しました: {e}")


