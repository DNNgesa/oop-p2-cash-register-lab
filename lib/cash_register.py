class CashRegister:
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        self.total = round(self.total + (price * quantity), 2)
        for _ in range(quantity):
            self.items.append(item)
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity,
        })

    def apply_discount(self):
        if not self.discount:
            print("There is no discount to apply.")
            return

        self.total = round(self.total * (1 - self.discount / 100), 2)
        formatted_total = int(self.total) if self.total == int(self.total) else self.total
        print(f"After the discount, the total comes to ${formatted_total}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            return

        last_tx = self.previous_transactions.pop()
        self.total = round(self.total - (last_tx["price"] * last_tx["quantity"]), 2)
        for _ in range(last_tx["quantity"]):
            if self.items:
                self.items.pop()
