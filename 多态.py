class Car:
    def __init__(self, brand, color, model,onwer):
        self.brand = brand # 品牌
        self.color = color # 颜色
        self.model = model # 型号
        self.__owner = onwer # 所有者 私有属性


    def start(self):
        print(f"{self.brand} {self.model} is starting.")

    def run(self):
        self.__driver()
        print(f"{self.brand} {self.model} is running.")

    def stop(self):
        print(f"{self.brand} {self.model} is stopping.")

    def __driver(self):# 私有方法
        print(f"{self.brand} {self.model} is driven by {self.__owner}.")

    def getcharge(self):
        print(f"{self.brand} {self.model} is charged")

class oilcar(Car):
    def getcharge(self):
        print(f"{self.brand} {self.model} is charged by oil")

class electriccar(Car):
    def getcharge(self):
        print(f"{self.brand} {self.model} is charged by electricity")


def goch(car:Car):# 定义一个函数，参数为Car类
    car.getcharge()




if __name__ == '__main__':
    print(goch(oilcar("Toyota", "red", "Corolla", "Alice")))# 调用函数，参数为oilcar类
    print(goch(electriccar("Tesla", "black", "Model S", "Bob")))# 调用函数，参数为electriccar类
