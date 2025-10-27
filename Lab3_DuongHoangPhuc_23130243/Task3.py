from abc import ABC

class BookStore:
    def __init__(self,publications):
        self._publications = publications
    def __str__(self):
        publication = "\n".join([str(pub) for pub in self._publications])
        return f"BookStore: \n{publication}"

    # 1) Determine the type of each publication (Magazine or Reference).
    def getPublication(self):
        return {pub._title: pub.getType() for pub in self._publications}
    # 2) Whether a publication is a magazine and was published 10 years ago (from 2024).
    def from2024(self,year):
        for pub in self._publications:
            if pub.getyear() <= year - 10 and isinstance(pub,Magazines):
                return True
        return False

    # 3) Whether two publications are of the same type and by the same author.
    def checkpublication(self):
        for i in range(len(self._publications)):
            for j in range(i+1,len(self._publications)):
                p1 = self._publications[i]
                p2 = self._publications[j]
                if type(p1)==type(p2) and p1.getAuthor()==p2.getAuthor():
                    return True
        return False

    #4 Compute the cost of all publications in the bookstore.
    def costofall(self):
        total = 0
        for pub in self._publications:
            total+=pub.getPrice()
        return total

    # 5) Find the reference book with the chapter containing the most pages.
    def findreference(self):
        return max([pub for pub in self._publications if isinstance(pub,Reference)],key=lambda re:max([len(re.chapters)]))

    # 6) Check whether a magazine is in the bookstore based on its name.
    def checkMagezine(self,name):
        for pub in self._publications:
            if isinstance(pub,Magazines) and Magazines.getName(pub) == name:
                return True
        return False

    # 7) Find all magazines published in a given year.
    def findAllMagazines(self,year):
        return [pub for pub in self._publications if isinstance(pub,Magazines) and pub.getyear()==year]

class Publication(ABC):
    def __init__(self,title,numberofpages,yearofpublication,author,price):
        self._title = title
        self._numberofpages = numberofpages
        self._yearofpublication = yearofpublication
        self._author = author
        self._price = price
    def getyear(self):
        return self._yearofpublication
    def getTitle(self):
        return self._title
    def getPrice(self):
        return self._price
    def getAuthor(self):
        return self._author
    def getType(self):
        return self.__class__.__name__
    def __str__(self):
        return f"Publication{self._title, self._numberofpages, self._yearofpublication, self._author, self._price}"

class Magazines(Publication):
    def __init__(self,name,title,numberofpages,yearofpublication,author,price):
        super().__init__(title,numberofpages,yearofpublication,author,price)
        self.__name = name
    def getTitle(self):
        return self._title
    def getName(self):
        return self.__name
    def getAuthor(self):
        return self._author
    def __str__(self):
        return f"Magazines {self.__name,self._title,self._numberofpages, self._yearofpublication, self._author, self._price}"

class Reference(Publication):
    def __init__(self,field,chapters,title,numberofpages,yearofpublication,author,price):
        super().__init__(title,numberofpages,yearofpublication,author,price)
        self.__field = field
        self.chapters = chapters
    def __str__(self):
        chap = ", ".join([str(chapter) for chapter in self.chapters])
        return f"Reference {self.__field,chap,self._title,self._numberofpages, self._yearofpublication, self._author, self._price}"

class Chapter:
    def __init__(self,title,numberofpages):
        self.__title = title
        self.__numberofpages = numberofpages

    def __str__(self):
        return f"Chapter{self.__title,self.__numberofpages}"
    def getpage(self):
        return self.__numberofpages

chapters1 = [ Chapter("Nhung ke mong mo", 20),
              Chapter("Kho tam", 40)]
chapters2 = [Chapter("Song cho thuc tai", 26),
             Chapter("Yang Huang Fu", 34)]

r1 = Reference("education",chapters1,"Rich dad Poor dad",45,2016,"Phuc",20000)
r2 = Reference("sports",chapters2,"Nguoi giau co nhat",25,2014,"HoangPhuc",40000)

m1 = Magazines("Sach ban chay nhat","BMW",30,2016,"DuongPhuc",21100)
m2 = Magazines("Nguoi ban hang gioi nhat","Ban hang",60,2014,"DuongPhuc",211205)
m3 = Magazines("Nguoi ban hang gioi nhat","Ban hang",60,2015,"DuongPhuc",211205)

name = "Sach ban chay nhat"

bookstore = BookStore([r1,r2,m1,m2,m3])

print(bookstore)
print("Định nghĩa từng loại ấn phẩm: ",bookstore.getPublication())
print("Là magazine và xuất bản 10 năm trước: ",bookstore.from2024(2024))
print("Ấn phẩm cùng loại và cùng lên tác giả: ",bookstore.checkpublication())
print("Tổng price của tất cả các ấn phẩm: ",bookstore.costofall())
print("Tìm reference dựa vào số trang trong chapter lớn nhất: ",bookstore.findreference())
print("Kiểm tra magazine trong bookstore dựa và name: ",bookstore.checkMagezine(name))
print("Tìm magazine xuất bản dựa vào năm:")
for m in bookstore.findAllMagazines(2016):
    print(m)


