import os
import time
import json

class NeonClicker:
    def __init__(self):
        self.balance = 0
        self.click_power = 1
        self.auto_income = 0
        self.level = 1
        self.exp = 0
        self.load_game()

    def save_game(self):
        data = {
            "balance": self.balance,
            "click_power": self.click_power,
            "auto_income": self.auto_income,
            "level": self.level,
            "exp": self.exp
        }
        with open("save_data.json", "w") as f:
            json.dump(data, f)

    def load_game(self):
        if os.path.exists("save_data.json"):
            try:
                with open("save_data.json", "r") as f:
                    data = json.load(f)
                    self.balance = data.get("balance", 0)
                    self.click_power = data.get("click_power", 1)
                    self.auto_income = data.get("auto_income", 0)
                    self.level = data.get("level", 1)
                    self.exp = data.get("exp", 0)
            except:
                pass

    def draw_ui(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print("="*50)
        print(f"       >>> NEON BREAKER v1.0 <<<")
        print("="*50)
        print(f" УРОВЕНЬ: {self.level} | ОПЫТ: {self.exp}/{self.level * 100}")
        print(f" БАЛАНС:  ${self.balance:.2f} Нейро-коинов")
        print(f" МОЩНОСТЬ КЛИКА: {self.click_power} | АВТОДОХОД: ${self.auto_income}/сек")
        print("-" * 50)
        print(" [Enter] - Кликнуть (зарабатывать деньги)")
        print(f" [1] - Улучшить клик (Цена: ${self.click_power * 10})")
        print(f" [2] - Купить сервер (Автодоход +1) (Цена: {(self.auto_income + 1) * 50})")
        print(" [0] - Выход и сохранение")
        print("-" * 50)

    def run(self):
        last_auto_time = time.time()
        while True:
            # Проверка автодохода каждую секунду
            if time.time() - last_auto_time >= 1:
                self.balance += self.auto_income
                last_auto_time = time.time()
                self.draw_ui()

            # Ждем ввода от игрока
            choice = input("Действие: ")
            
            if choice == "": # Нажат Enter
                self.balance += self.click_power
                self.exp += 1
                if self.exp >= self.level * 100:
                    self.level += 1
                    self.exp = 0
                    print("!!! НОВЫЙ УРОВЕНЬ !!!")
                    time.sleep(0.5)
            elif choice == "1":
                cost = self.click_power * 10
                if self.balance >= cost:
                    self.balance -= cost
                    self.click_power += 1
                else:
                    print("Недостаточно денег!")
                    time.sleep(0.5)
            elif choice == "2":
                cost = (self.auto_income + 1) * 50
                if self.balance >= cost:
                    self.balance -= cost
                    self.auto_income += 1
                else:
                    print("Недостаточно денег!")
                    time.sleep(0.5)
            elif choice == "0":
                self.save_game()
                print("Прогресс сохранен. Выходим...")
                break
            self.draw_ui()

if __name__ == "__main__":
    game = NeonClicker()
    game.run()
