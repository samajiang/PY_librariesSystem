from json import __main__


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

    def getonwer(self):
        return self.__owner[0:1]+"***"

    def getcharge(self):
        print(f"{self.brand} {self.model} is charged")

# 继承父类Car的子类electriccar，表示电动汽车
class electriccar(Car):
    # 重写父类的getcharge方法
    def getcharge(self):
        super().getcharge()
        print(f"{self.brand} {self.model} 加油")

if __name__ == '__main__':
    # my_car = Car("Toyota", "red", "Corolla", "Alice")
    # my_car.start()
    # my_car.run()
    # my_car.stop()
    # print(my_car.getonwer())
    my_electric_car = electriccar("Tesla", "black", "Model S", "Bob")
    my_electric_car.start()
    my_electric_car.run()
    my_electric_car.stop()
    my_electric_car.getcharge()

