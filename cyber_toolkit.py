import hashlib
import base64
import random
import string

class CyberSecurityToolkit:
    def __init__(self):
        self.version = "1.0.0"
        self.author = "Anastasia (Team: 403 Forbidden)"

    def generate_password(self, length=16):
        alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
        return "".join(random.choice(alphabet) for _ in range(length))

    def check_password_strength(self, password):
        score = 0
        if len(password) >= 12: score += 2
        elif len(password) >= 8: score += 1
        if any(c.isdigit() for c in password): score += 1
        if any(c.isupper() for c in password) and any(c.islower() for c in password): score += 1
        if any(c in string.punctuation for c in password): score += 1
        
        levels = {0: "Критически слабый", 1: "Слабый", 2: "Ниже среднего", 
                  3: "Средний", 4: "Надёжный", 5: "Максимальная защита"}
        return f"Оценка: {score}/5 ({levels[score]})"

    def create_hashes(self, text):
        encoded = text.encode("utf-8")
        return {
            "MD5": hashlib.md5(encoded).hexdigest(),
            "SHA-256": hashlib.sha256(encoded).hexdigest()
        }

    def ctf_encoder(self, text):
        encoded = text.encode("utf-8")
        return {
            "Base64": base64.b64encode(encoded).decode("utf-8"),
            "HEX": encoded.hex().upper()
        }

    def check_url_safety(self, url):
        warnings = []
        if not url.startswith("https://"):
            warnings.append("Нет защищённого протокола HTTPS")
        if "@" in url or "-" in url.split("//")[-1].split("/")[0]:
            warnings.append("Подозрительные символы в домене (риск фишинга)")
        if any(word in url.lower() for word in ["login", "verify", "free", "gift", "bank"]):
            warnings.append("Обнаружены триггерные слова фишинговых сайтов")
        
        return warnings if warnings else ["Базовая проверка пройдена: явных угроз не найдено"]

def main():
    tool = CyberSecurityToolkit()
    print(f"=== CyberSecurity Toolkit v{tool.version} | {tool.author} ===")
    print("1. Проверить свой пароль")
    print("2. Сгенерировать надёжный пароль")
    print("3. Получить MD5 и SHA-256 хеши строки")
    print("4. Закодировать текст для CTF (Base64 / HEX)")
    print("5. Проверить ссылку на фишинг")

    choice = input("\nВыбери инструмент (1-5): ")

    if choice == "1":
        pwd = input("Введи пароль: ")
        print(tool.check_password_strength(pwd))
    elif choice == "2":
        print("Твой новый пароль:", tool.generate_password())
    elif choice == "3":
        txt = input("Введи текст для хеширования: ")
        hashes = tool.create_hashes(txt)
        for algo, val in hashes.items():
            print(f"{algo}: {val}")
    elif choice == "4":
        txt = input("Введи текст для кодирования: ")
        res = tool.ctf_encoder(txt)
        for fmt, val in res.items():
            print(f"{fmt}: {val}")
    elif choice == "5":
        link = input("Вставь ссылку для анализа: ")
        for msg in tool.check_url_safety(link):
            print(f"- {msg}")
    else:
        print("Неверный выбор.")

if __name__ == "__main__":
    main()
