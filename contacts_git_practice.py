# 通讯录管理程序（Git 练习用）
# 你今天要用这个文件来学 Git init / add / commit

import json
import os

DATA_FILE = "contacts.json"

class ContactBook:
    def __init__(self):
        self.contacts = []
        self.load()

    def load(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                self.contacts = json.load(f)
        else:
            self.contacts = []

    def save(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.contacts, f, ensure_ascii=False, indent=2)

    def add(self, name, phone):
        self.contacts.append({"name": name, "phone": phone})
        self.save()
        print(f"[OK] 已添加: {name}")

    def list_all(self):
        if not self.contacts:
            print("[i] 通讯录为空")
            return
        for i, c in enumerate(self.contacts, 1):
            print(f"  {i}. {c['name']} - {c['phone']}")

    def search(self, keyword):
        results = [c for c in self.contacts if keyword in c['name']]
        if results:
            for c in results:
                print(f"  {c['name']} - {c['phone']}")
        else:
            print(f"[X] 没找到: {keyword}")

    def delete(self, name):
        before = len(self.contacts)
        self.contacts = [c for c in self.contacts if c['name'] != name]
        if len(self.contacts) < before:
            self.save()
            print(f"[OK] 已删除: {name}")
        else:
            print(f"[X] 没找到: {name}")


def main():
    book = ContactBook()
    while True:
        cmd = input("\n[s]显示 [a]添加 [d]删除 [f]查找 [q]退出: ").strip().lower()
        if cmd == "q":
            break
        elif cmd == "s":
            book.list_all()
        elif cmd == "a":
            name = input("姓名: ").strip()
            phone = input("电话: ").strip()
            book.add(name, phone)
        elif cmd == "d":
            name = input("要删除的姓名: ").strip()
            book.delete(name)
        elif cmd == "f":
            keyword = input("搜索关键词: ").strip()
            book.search(keyword)
        else:
            print("[X] 无效命令")

if __name__ == "__main__":
    main()

print(f"sum{1 + 1}")