# -*- coding: utf-8 -*-
"""
Created on Mon May 25 15:56:17 2026

@author: USER
"""
import os

#%%新增
def create_or_append_file(file_path, content, mode='a'):
    """
    【新增 / 續寫】 檔案
    :param file_path: 檔案路徑
    :param content: 要寫入的文字內容
    :param mode: 'w' 為覆蓋寫入，'a' 為接續寫入（預設）
    """
    try:
        with open(file_path, mode, encoding='utf-8') as f:
            f.write(content + '\n')
        print(f"成功寫入檔案：{file_path}")
    except Exception as e:
        print(f"寫入檔案時發生錯誤: {e}")

def create_or_append_file(file_path, content, mode='a'):
    """
    【新增 / 續寫】 檔案
    :param file_path: 檔案路徑
    :param content: 要寫入的文字內容
    :param mode: 'w' 為覆蓋寫入，'a' 為接續寫入（預設）
    """
    try:
        with open(file_path, mode, encoding='utf-8') as f:
            f.write(content + '\n')
        print(f"成功寫入檔案：{file_path}")
    except Exception as e:
        print(f"寫入檔案時發生錯誤: {e}")


def read_file(file_path):
    """
    【讀取】 檔案內容（輔助修改與確認）
    :param file_path: 檔案路徑
    :return: 檔案內容字串，若檔案不存在則回傳 None
    """
    if not os.path.exists(file_path):
        print(f"錯誤：找不到檔案 {file_path}")
        return None
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"讀取檔案時發生錯誤: {e}")
        return None


def modify_file_replace(file_path, old_text, new_text):
    """
    【修改】 檔案內容（特定文字替換）
    :param file_path: 檔案路徑
    :param old_text: 被替換的舊字串
    :param new_text: 準備替換的新字串
    """
    content = read_file(file_path)
    if content is None:
        return

    if old_text not in content:
        print(f"提示：檔案中找不到目標文字 '{old_text}'，未做任何修改。")
        return

    # 進行字串替換並重新寫入
    updated_content = content.replace(old_text, new_text)
    create_or_append_file(file_path, updated_content, mode='w')
    print(f"修改成功：已將 '{old_text}' 替換為 '{new_text}'")


def delete_file(file_path):
    """
    【刪除】 整個檔案
    :param file_path: 檔案路徑
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"成功刪除檔案：{file_path}")
        else:
            print(f"提示：檔案 {file_path} 本來就不存在。")
    except Exception as e:
        print(f"刪除檔案時發生錯誤: {e}")

#%%讀取
def read_file(file_path):
    """
    【讀取】 檔案內容（輔助修改與確認）
    :param file_path: 檔案路徑
    :return: 檔案內容字串，若檔案不存在則回傳 None
    """
    if not os.path.exists(file_path):
        print(f"錯誤：找不到檔案 {file_path}")
        return None
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"讀取檔案時發生錯誤: {e}")
        return None

#%%修改
def modify_file_replace(file_path, old_text, new_text):
    """
    【修改】 檔案內容（特定文字替換）
    :param file_path: 檔案路徑
    :param old_text: 被替換的舊字串
    :param new_text: 準備替換的新字串
    """
    content = read_file(file_path)
    if content is None:
        return

    if old_text not in content:
        print(f"提示：檔案中找不到目標文字 '{old_text}'，未做任何修改。")
        return

    # 進行字串替換並重新寫入
    updated_content = content.replace(old_text, new_text)
    create_or_append_file(file_path, updated_content, mode='w')
    print(f"修改成功：已將 '{old_text}' 替換為 '{new_text}'")

#%%
def delete_file(file_path):
    """
    【刪除】 整個檔案
    :param file_path: 檔案路徑
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"成功刪除檔案：{file_path}")
        else:
            print(f"提示：檔案 {file_path} 本來就不存在。")
    except Exception as e:
        print(f"刪除檔案時發生錯誤: {e}")






#%%-------------------------------------------------------




















