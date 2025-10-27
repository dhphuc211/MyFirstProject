from datetime import date

class Product:
    def __init__(self,pid,name,category,price):
        self.__pid = pid
        self.__name = name
        self.__category = category
        self.__price= price
    def getPrice(self):
        return self.__price
    def getName(self):
        return self.__name
    def getCategory(self):
        return self.__category
    def __str__(self):
        return f"{self.__pid}, {self.__name}, {self.__category}, {self.__price}"
    def __repr__(self):
        return self.__str__()
class Customer:
    def __init__(self,cid,name,tier):
        self.__cid=cid
        self.__name=name
        self.__tier=tier
    def getCid(self):
        return self.__cid
    def getTier(self):
        return self.__tier
    def __str__(self):
        return f"({self.__cid}, {self.__name}, tier={self.__tier})"
class OrderItem:
    def __init__(self,quantity,p):
        self.__quantity=quantity
        self.__p=p
    def __str__(self):
        return f"({self.__p},{self.__quantity})"
    def getProduct(self):
        return self.__p

class Order:
    def __init__(self,oid,status,orderDate,deliveryDate,customer,items):
        self.__oid = oid
        self.__status = status
        self.__orderDate = orderDate
        self.__deliveryDate=deliveryDate
        self.__customer = customer
        self.__items = items
    def __str__(self):
        items_str = " ".join([str(item) for item in self.__items])
        return f"{self.__oid}, {self.__status},{self.__orderDate}, {self.__deliveryDate},{self.__customer},{items_str}"
    def __repr__(self):
        return self.__str__()
    def getOid(self):
        return self.__oid
    def getCustomer(self):
        return self.__customer
    def getItem(self):
        return self.__items
    # cho câu 7 dựa vào ngày đặt hàng
    def getOrderDate(self):
        return self.__orderDate
    #1 Nhận tất cả các sản phẩm với đk là sp có thuộc category và giá của chúng có lớn hơn threshold
    def allProducts1(self,category,threshold):
        # lst = []
        # for item in self.__items:
        #     product = item.getProduct()
        #     if product.getCategory()==category and product.getPrice()>threshold:
        #         lst.append(product)
        # return lst
        return [item.getProduct() for item in self.__items if item.getProduct().getPrice()>threshold and item.getProduct().getCategory()==category]
    #2 Nhận tất cả sản phẩm dựa vào category và giá giảm 10%
    def allProducts2(self,category):
        # lst = []
        # for item in self.__items:
        #     product = item.getProduct()
        #     if product.getCategory()==category:
        #         price=product.getPrice() - product.getPrice()*0.1
        #         lst.append((product,price))
        # return lst
        return [(item.getProduct(), item.getProduct().getPrice()*0.9) for item in self.__items if item.getProduct().getCategory() == category]
    #3 Sản phẩm rẻ nhất dựa vào category
    def cheapest(self,category):
        # lst = []
        # for item in self.__items:
        #     product = item.getProduct()
        #     if product.getCategory()==category:
        #         lst.append(product)
        # return min(lst,key=lambda x:x.getPrice())
        return min((item.getProduct() for item in self.__items if item.getProduct().getCategory()==category),key = lambda x:x.getPrice(),default=None)

    #4 Thống kê sản pham bởi category
    def statistics(self):
        return {category:[item.getProduct() for item in self.__items if item.getProduct().getCategory()==category] for category in {item.getProduct().getCategory() for item in self.__items}}
    #5 key là category và value là sản phẩm đắt nhất
    def mostExpensiveProduct(self):
        return {category:max([item.getProduct() for item in self.__items if item.getProduct().getCategory()==category],key=lambda x:x.getPrice()) for category in {item.getProduct().getCategory() for item in self.__items}}

class OrderManager:
    def __init__(self,orders):
        self.__orders = orders
    def __str__(self):
        return " ".join([str(order) for order in self.__orders])
    #6 Nhận vào các orders có product dựa vào category
    def getAllOrder(self,category):
        # lst = []
        # for order in self.__orders:
        #     for item in order.getItem():
        #         product = item.getProduct()
        #         if product.getCategory()==category:
        #             lst.append(order)
        # return lst
        return {order for order in self.__orders for item in order.getItem() if item.getProduct().getCategory()==category}
    #7 get all products ordered by a custumer with a tier 2 from 01/2/2025 to 01/04/2025
    def getAllProduct(self):

        d1 = date(2025, 2, 1)
        d2 = date(2025, 4, 1)
        # lst = []
        # for order in self.__orders:
        #     customer = order.getCustomer()
        #     for item in order.getItem():
        #         product = item.getProduct()
        #         if d1<=order.getOrderDate()<=d2 and customer.getTier() == 2:
        #             lst.append(product)
        # return lst
        return [item.getProduct() for order in self.__orders if d1<=order.getOrderDate()<=d2 and order.getCustomer().getTier() == 2 for item in order.getItem()]
    #8 get 3 recent orders
    def orderRecent(self):
      return sorted(self.__orders,key=lambda x:x.getOrderDate(),reverse=True)[:3]
    #9 Get all orders ordered on 15/03/2025
    def getAllOrders(self):
        d3 = date(2025, 3, 15)
        # lst = []
        # for order in self.__orders:
        #     if order.getOrderDate() == d3:
        #         lst.append(order)
        # return lst
        return[order for order in self.__orders if order.getOrderDate()==d3]
    #10 Cost of all orders in 2/2025
    def costOfAllOrders(self):
        # Năm 2025 không phải năm nhuần nên có 28 ngày
        d4 = date(2025, 2, 1)
        d5 = date(2025, 2, 28)
        # cost = 0
        # for order in self.__orders:
        #     if d4<=order.getOrderDate()<=d5:
        #         for item in order.getItem():
        #             cost+=item.getProduct().getPrice()
        # return cost
        return sum(item.getProduct().getPrice() for order in self.__orders if d4<=order.getOrderDate()<=d5 for item in order.getItem())
    #11 Average cost of all orders bought on 15/03/2025
    def averageCostOfAll(self):
        # cost = 0
        # count = 0
        # for order in self.__orders:
        #     if order.getOrderDate()==date(2025,3,15):
        #         for item in order.getItem():
        #             count+=1
        #             cost += item.getProduct().getPrice()
        # return cost/count
        price = [item.getProduct().getPrice() for order in self.__orders if order.getOrderDate()==date(2025,3,15) for item in order.getItem()]
        return sum(price)/len(price) if price else 0

    #12 Get statistics for each order and the number of products (key: oid, value: the number of products in the corresponding order)
    def getStatistics(self):
        return {order.getOid():len([item.getProduct() for item in order.getItem()]) for order in self.__orders}

    #13 Get statistics of orders by customer (key: cid, value: list of orders bought by the corresponding customer
    # chú ý là đơn hàng mà khách hàng đã mua nghĩa là phần cid trong order phải bằng cid trong customer
    def getStatisticsOrders(self):
        return {cid:[order for order in self.__orders if order.getCustomer().getCid()==cid] for cid in {order.getCustomer().getCid() for order in self.__orders}}

    #14 Get statistics of orders and their cost (key: oid, value: cost)
    def getStatisticsOrderCost(self):
        return {order.getOid():sum(item.getProduct().getPrice() for item in order.getItem()) for order in self.__orders}

c1 = Customer(12,"Phuc",2)
c2 = Customer(123,"PhucHoang",4)
c3 = Customer(1234,"HoangPhuc",3)

p1 = Product(2313,"Yang","abc",20000)
p2 = Product(2314,"Huang","ade",12500)
p3 = Product(2312,"Fu","abc",15000)

o1 = OrderItem(200,p1)
o2 = OrderItem(400,p3)
o3 = OrderItem(300,p2)

or1 = Order(201,"good",date(2025,3,15),date(2025,4,20),c1,[o1,o2])
or2 = Order(203,"already",date(2025,2,15),date(2025,6,21),c2,[o2,o3])
or3 = Order(202,"hen hao",date(2025,1,15),date(2025,2,2),c3,[o3,o1])

m1 = OrderManager([or1,or2,or3])
# Lý do thấy main...object at là đang print là cả list chứa tuple, phải dùng thêm phương thức __repr__ return self.__str__ trả về các đối tượng bên trong của list
print("===============1===============")
print(or2.allProducts1("ade",10000))

print("===============2===============")
print(or2.allProducts2("ade"))

print("===============3===============")
print(or1.cheapest("abc"))

print("===============4===============")
print(or3.statistics())

print("===============5===============")
print(or2.mostExpensiveProduct())

print("===============6===============")
print(m1.getAllOrder("abc"))

print("===============7===============")
print(m1.getAllProduct())

print("===============8===============")
print(m1.orderRecent())

print("===============9===============")
print(m1.getAllOrders())

print("===============10===============")
print(m1.costOfAllOrders())

print("===============11===============")
print(m1.averageCostOfAll())

print("===============12===============")
print(m1.getStatistics())

print("===============13===============")
print(m1.getStatisticsOrders())

print("===============14===============")
print(m1.getStatisticsOrderCost())
