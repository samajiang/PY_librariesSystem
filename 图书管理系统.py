import json
#书籍类
class Book:
    def __init__(self, book_id,book_title, book_author,total_number):
        self.book_id = book_id
        self.book_title = book_title
        self.book_author = book_author
        self.total_number = total_number
        self.__available_number = total_number


    def borrow_book(self):
        if self.__available_number > 0:
            self.__available_number -= 1
            return True
        else:
            return False

    def return_book(self):
        if self.__available_number < self.total_number:
            self.__available_number += 1
            return True
        else:
            return False

    def get_available_number(self):
        return self.__available_number

#抽象类，只能被继承，不能被实例化，作用是规定子类必须实现某些方法，强制子类遵守一定的规则
#python中的ABC模块提供了实现抽象类的装饰器和工具，通过继承ABC类并使用abstractmethod装饰器，可以定义抽象方法
from abc import ABC, abstractmethod



#用户类
class Member(ABC):
    def __init__(self,card_id, member_name,password):
        self.card_id = card_id
        self.member_name = member_name
        self.__password = password
        self.__borrowed_books = []


    def borrow_book(self, book):
        #判断当前会员是否达到最高借书数量限制
        if len(self.__borrowed_books)>self.get_maxbook():
            print("当前会员可借书数量已达到上限，请归还书籍后再借书")
            return False

        else:
            if book.borrow_book():
                self.__borrowed_books.append(book)
                print("借书成功", book.book_title)
                return True
            else:
                print("借书失败，书籍已借完")
                return False



    def return_book(self, book):
        if book in self.__borrowed_books:
            self.__borrowed_books.remove(book)
            book.return_book()
            print("还书成功", book.book_title)
            return True
        else:
            print("还书失败，书籍不在会员借书列表中")
            return False


    def get_borrowed_books(self):
        return self.__borrowed_books

    def get_password(self):
        return self.__password


    #获取会员可借最大数量限制(需要在子类中重写方法实现，具体逻辑根据业务需求而定)
    @abstractmethod  # 使用abstractmethod装饰器标记抽象方法
    def get_maxbook(self) -> int:
        return 0


#普通用户类
class normal_member(Member):
    def get_maxbook(self) -> int:
        return 3

#VIP用户类
class vip_member(Member):
    def __init__(self,card_id, member_name,password,vip_level):
        super().__init__(card_id, member_name, password)
        self.vip_level = vip_level


    def get_maxbook(self) -> int:
        return 6 + self.vip_level


#图书管理系统类
class library_system:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.current_member: Member|None = None
        self.load_books()
        self.load_members()


    def load_books(self):
        with open('./data/books.json', 'r', encoding='utf-8') as f:
          bookdata = json.load(f)
        for book in bookdata:
            self.books[book['编号']] = Book(book['编号'], book['标题'], book['作者'], book['数量'])  # 将书籍添加到字典中，方便后续查询
        print('书籍数据加载完成')

    def load_members(self):
        with open('./data/members.json', 'r', encoding='utf-8') as f:
            memberdata = json.load(f)
        for member in memberdata:
            if member['卡号'].startswith('V'):
                self.members[member['卡号']] = vip_member(member['卡号'], member['姓名'], member['密码'], member['会员等级'])
            else:
                self.members[member['卡号']] = normal_member(member['卡号'], member['姓名'], member['密码'])
        print('用户数据加载完成')
        print(self.members)


    def login(self):
        print('正在登录...')
        while True:
            card_id = input('请输入卡号：')
            password = input('请输入密码：')
            if card_id in self.members and self.members[card_id].get_password() == password:
                self.current_member = self.members[card_id]
                print('登录成功')
                print(f'欢迎{self.current_member.member_name}进入图书馆系统')
                return True
            else:
                print('登录失败')
                continue


    def borrow_book(self):
        print('正在借书...')
        #展示当前图书馆所有书籍
        for book in self.books.values():
            print(f'编号：{book.book_id}, 标题：{book.book_title}, 作者：{book.book_author}, 数量：{book.total_number}, 剩余数量：{book.get_available_number()}')
        bbook_id = input('请输入借书的编号：')
        if bbook_id in self.books:
            self.current_member.borrow_book(self.books[bbook_id])
            print(f'借书成功，剩余数量：{self.books[bbook_id].get_available_number()}')
        else:
            print('借书失败，书籍不存在')


    def return_book(self):
        print('正在还书...')
        print('已借的图书：')
        for book in self.current_member.get_borrowed_books():
            print(f'编号：{book.book_id}, 标题：{book.book_title}, 作者：{book.book_author}')
        rbook_id = input('请输入还书的编号：')
        if rbook_id in self.books:
            self.current_member.return_book(self.books[rbook_id])
            print('还书成功')
        else:
            print('还书失败，书籍不存在')


    def query_borrowed_books(self):
        print('正在查询借书...')
        for book in self.current_member.get_borrowed_books():
            print(f'编号：{book.book_id}, 标题：{book.book_title}, 作者：{book.book_author}')


    def run(self):
        if self.login():
            while True:
                print('\n1,借书')
                print('\n2,还书')
                print('\n3,查询借书')
                print('\n4,退出系统')
                choice = input('请输入你的选择：')

                match choice:
                    case '1':
                        self.borrow_book()
                    case '2':
                        self.return_book()
                    case '3':
                        self.query_borrowed_books()
                    case '4':
                        print('退出系统')
                        break
                    case _:
                        print('无效的选择，请重新输入')
                        continue

if __name__ == '__main__':
    library = library_system()
    library.run()
