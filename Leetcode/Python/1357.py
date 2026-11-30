class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.customer = 1
        self.discount = discount
        self.map = {}
        for good, price in zip(products, prices):
            self.map[good] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        total = 0
        discount = self.discount if self.customer % self.n == 0 else 0
        self.customer += 1
        for p, q in zip(product, amount):
            total += (self.map[p] * q)
        return total * (100 - discount) / 100



# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
