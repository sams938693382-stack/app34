class BankAccount:
    def __init__(self, owner, balance, card):
        self.owner = owner
        self.balance = balance
        self.card = card
        self.history = []

    def show_info(self):
        print("Egasi:", self.owner)
        print("Balans:", self.balance)
        print("Karta:", self.card)

    def add_money(self, money):
        self.balance += money
        self.history.append(f"+ {money}")
        print("Pul qoshildi")

    def remove_money(self, money):
        if self.balance >= money:
            self.balance -= money
            self.history.append(f"- {money}")
            print("Pul yechildi")
        else:
            print("Balans yetarli emas")

    def check_balance(self):
        print("Balans:", self.balance)

    def transfer(self, other, money):
        if self.balance >= money:
            self.balance -= money
            other.balance += money
            self.history.append(f"Transfer - {money}")
            other.history.append(f"Transfer + {money}")
            print("Transfer bajarildi")
        else:
            print("Xatolik")

    def history_show(self):
        for h in self.history:
            print(h)

    def change_card(self, new_card):
        self.card = new_card
        print("Karta ozgardi")

    def bonus(self):
        self.balance += 1000
        print("Bonus berildi")

    def clear_history(self):
        self.history.clear()
        print("History ochirildi")


a1 = BankAccount("Ali", 500000, "9860")
a2 = BankAccount("Vali", 300000, "5440")

a1.show_info()
a1.add_money(200000)
a1.remove_money(100000)
a1.check_balance()
a1.transfer(a2, 50000)
a1.history_show()
a1.change_card("8600")
a1.bonus()
a1.clear_history()
a2.check_balance()