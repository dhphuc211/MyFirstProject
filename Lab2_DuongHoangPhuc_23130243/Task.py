#Task 1
def input_n(n):
     lst = []
     for i in range(1,n+1):
         x = int(input())
         lst.append(x) # nhận vào x từ x1...xn
     return max(lst),min(lst),sum(lst)
print("Giá trị max min sum trong L")
print(input_n(3))

def sort(n):
     lst = []
     for i in range(1,n+1):
         x= int(input())
         lst.append(x)
     return sorted(lst)
print("trả về list sắp xếp")
print(sort(3))

def pos_neg(n):
      lst = []
      for i in range(1,n+1):
         x = int(input())
         lst.append(x)
      pos_L = [x for x in lst if x >0]
      neg_L = [x for x in lst if x <0]
      return len(pos_L),len(neg_L)

print("(số dương, số âm)")
print(pos_neg(3))

# Task2
# đếm các phần chuỗi trung lập

def distinct(s):
    str = s.split(" ") # bỏ qua những space
    map={}#sử dụng map
    for i in str: #duyệt qua từng chuỗi trong str
        map[i]=map.get(i,0)+1 #getOrDefault trong Java

    count = 0
    for x in map: #mặc định duyệt values
        if map[x] == 1: count+=1
    return count
print(distinct("Nong Lam University Ho Chi Minh City Viet Nam Nong Lam University"))

# số lần xuất hiện của mỗi từ trong chuỗi
def times(s):
    str = s.split(" ")
    map = {}
    for i in str:
        map[i] = map.get(i,0)+1
    return map
print(times("Nong Lam University Ho Chi Minh City Viet Nam Nong Lam University"))

# đếm số lần xuất hiện và sắp xếp theo chiều tăng dần
def sort(s):
    str = s.split(" ")
    map = {}
    for i in str:
        map[i] = map.get(i,0)+1
    return sorted(map.items())
print(sort("Nong Lam University Ho Chi Minh City Viet Nam Nong Lam University"))

# tìm chữ phổ biến nhất trong trường hợp này sẽ xuất ra(Nong,Lam,University) tuy nhiên nếu trong chuỗi có xuất hiện thêm chữ Nong nữa thì ta phải bỏ 2 chữ ngoài sau đó
def most_popular(s):
    str = s.split(" ")
    map = {}
    list = [] # tạo một list để chứ chuỗi mới từ chuỗi phổ biến nhất
    for i in str:
        map[i] = map.get(i,0)+1
    max = 0
    for x in map:
        if map[x]>max:
            max = map[x]
            list.clear()
            list.append(x)
        elif map[x]==max:
            list.append(x)
    return list
print(most_popular("Nong Lam University Ho Chi Minh City Viet Nam Nong Lam University"))

# Task 3
def task_3(list):
    return list ==sorted(list) or list == sorted(list,reverse=True)
print(task_3([10,11,12,20]))
print(task_3([10,9,12]))


#Task 4
# Nhận vào list trả về list mới nếu list ban đầu có giá trị (-1) thì ta thực hiện việc lấy giá trị trước đó thay cho giá trị -1
def missing_values(lst):
    n = len(lst)
    for i in range(n):
        if lst[i] == -1: # nếu phần từ = -1 thì rán nó cho phần tử trước đó
            lst[i] = lst[i-1]
    return lst
print("Task 4")
print(missing_values([10,11,12,-1,14,16,17,19,20]))
print(missing_values([10,11,12,-1,14,16,-1,19,-1,20]))

# Task 5

def fill_missing_values_1(lst):
    n = len(lst)
    for i in range(n):
        if lst[i] == -1: # chúng ta cần tránh trường hợp giá trị -1 nằm cuối list nếu là bài toán NN thì tôi nghĩ là không cần
            if i == n-1:
                lst[i] = lst[i-1]
            else:
                lst[i] = lst[i+1]+1
    return lst
print("fill_missing_values_1")
print(fill_missing_values_1([9, 10, 11, 12, -1, 14, 16, 19, 20, 24]))
print(fill_missing_values_1([10,11,12,-1,14,16,-1,19,-1,20,-1]))
# [9, 10, 11, 12, -1, 14, 16, 19, 20, 24] đầu vào của chúng ta trong bài toán trung vị dù tôi làm ra kết quả đúng như tôi nghỉ chỉ trong 1 vài trường hợp thôi vì logic của bài toán trung vị là tổng tất cả các phần tử chia cho số lượng phần tử có trong list
def fill_missing_values_2(lst):
    n = len(lst)
    for i in range(n):
        if lst[i]==-1:
            lst[i] = lst[n//2 if n%2==0 else (n-1)//2]
    return lst
print("fill_missing_values_2")
print(fill_missing_values_2([9, 10, 11, 12, -1, 14, 16, 19, 20, 24]))
# [9, 10, 11, 12, 14, 14, 16, 19, 20, 24] đầu ra bài toán

def fill_missing_values_3(lst):
    n = len(lst)
    for i in range(n):
        if lst[i] == -1:
            lst[i] = lst[i-1]
    return lst
print("fill_missing_values_3")
print(fill_missing_values_3([9, 10, 11, 12, -1, 14, 16, 19, 20, 24]))

#Task 6
 #ý tưởng là chia chuỗi thành 3 dòng riêng biệt có phần ký tự dùng map để lưu và phần giá trị dùng list
def indices(string):
    map = {}
    str = string.split("\n")
    step = 0 # dùng để tính số bước hiện tại. do mỗi lần chạy xong 1 dòng thì index reset về 0
    # nên khi chạy hết dòng trên xuống dòng dưới thì nó sẽ = giá trị + 1 + step(là index cuối của dòng trên)
    for i in str:
        space = i.split(" ")
        for j in range(len(space)):
            lst = map.get(space[j],[])
            if j!=len(space)-1:
                lst.append(j+1+step)
            else:
                lst.append(-(j+1+step))
            map[space[j]]=lst
        step+=len(space)
    return map
print(indices('What have I\nWhat have I\nWhat have I done to deserve this'))

# task 6.1
# Kiểm tra xem có mấy từ trong map bị trùng
def distinct(string):
    map={}
    str = string.split("\n")
    for i in str:
        i.split(" ")
        for j in i:
            map[j] = map.get(j,0)+1
    count = 0
    for x in map:
        if map[x]==1: count += 1
    return count
print(distinct('What have I\nWhat have I\nWhat have I done to deserve this'))

# task 6.2
def printTable(map):
    string = max(len(key) for key in map)
    for key,val in map.items():
        value = ", ".join(str(v) for v in val)
        print(f"{key:<{string}}\t\t{value}")
print('Word\t\tWord Position(s)')
print('===========================')
printTable(indices('What have I\nWhat have I\nWhat have I done to deserve this'))

# task 6.3
def most_frequent(string):
    map = indices(string)
    max = 0
    lst = []
    for i in map:
        value = len(map.get(i))
        if value == max:
            lst.append(i)
        elif max<value:
            max = value
            lst.clear()
            lst.append(i)
    return lst
most_frequent('What have I\nWhat have I\nWhat have I done to deserve this')

# task 6.4
def rebuild_string(indices):
    rebuild = {}
    for word, positions in indices.items():
        for p in positions:
            rebuild[p] = word
    ordered = sorted(rebuild.items(), key=lambda x: abs(x[0]))
    result = []
    for pos, word in ordered:
        result.append(word)
        if pos < 0:
            result.append("\n")
        else:
            result.append(" ")
    print("".join(result).strip())
rebuild_string(indices('What have I\nWhat have I\nWhat have I done to deserve this'))












