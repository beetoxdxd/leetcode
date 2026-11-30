# Last updated: 29/11/2026, 11:11:33 p.m.
1class Cashier:
2    def __init__(
3        self, n: int, discount: int, products: List[int], prices: List[int]
4    ):
5        self.price = dict()
6        for product, price in zip(products, prices):
7            self.price[product] = price
8        self.n = n
9        self.discount = discount
10        self.custom_id = 0
11
12    def getBill(self, product: List[int], amount: List[int]) -> float:
13        self.custom_id += 1
14        payment = 0.0
15        for k, v in zip(product, amount):
16            payment += self.price[k] * v
17        if self.custom_id % self.n == 0:
18            payment -= payment * self.discount / 100
19        return payment