class MonHoc:
    def __init__(self,maSo,ten,soTinChi,loai):
        self.__maSo = maSo
        self.__ten = ten
        self.__soTinChi = soTinChi
        self.__loai = loai
    def getLoai(self):
        return self.__loai
    def getSoTinChi(self):
        return self.__soTinChi
    def getName(self):
        return self.__ten
    def __str__(self):
        return f"Mon Hoc: {self.__maSo,self.__ten,self.__soTinChi,self.__loai}"
    def __repr__(self):
        return self.__str__()
class GiangVien:
    def __init__(self,hoTen,namSinh,dsMonHoc):
        self.__hoTen = hoTen
        self.__namSinh = namSinh
        self.dsMonHoc = dsMonHoc
    #1
    def demSoMon(self,loai):
        return len([mh for mh in self.dsMonHoc if mh.getLoai()==loai])

    def sumSoTinChi(self):
        return sum(mh.getSoTinChi() for mh in self.dsMonHoc)
    def getMonHoc(self):
        return self.dsMonHoc
    def getHoTen(self):
        return self.__hoTen
    def getDsMonHoc(self):
        return self.dsMonHoc
    def __str__(self):
        return f"GiangVien: {self.__hoTen,self.__namSinh,self.dsMonHoc}"
    def __repr__(self):
        return self.__str__()

class Khoa:
    def __init__(self,ten,diaChi,dsgv):
        self.__ten = ten
        self.__diaChi = diaChi
        self.dsgv = dsgv
    def __str__(self):
        return f"{self.__ten,self.__diaChi,self.dsgv}"
    def __repr__(self):
        return self.__str__()
    # Khi viết hàm min max nên để ngoài sau nó default none nếu không sẽ tìm ẩn lỗi nếu list mà chúng ta đang duyệt mà rỗng thì 2 hàm này sẽ lôi
    def timGiangVienDayNhieuTinChiNhat(self):
        return max([gv for gv in self.dsgv],key = lambda x:x.sumSoTinChi(),default=None)

    #Thống kê môn học theo loại với key là loại của môn học và value là một danh sách chứa môn học
    #Đưa về mảng 2 chiều append vào list
    def thongKeMonHocTheoLoai(self):
        dsmhs = [mh.getMonHoc() for mh in [gv for gv  in self.dsgv]] # lấy ra danh sách giảng viên
        list = []
        for mh in dsmhs:
            for x in mh:
                list.append(x)
        return {key:[dsmh for dsmh in list if dsmh.getLoai()==key] for key in {mh.getLoai() for mh in list}}

    def timMonHoc(self,tenGiangVien,loai):
         lst = []
         for gv in self.dsgv:
             if gv.getHoTen() == tenGiangVien:
                for mh in gv.getDsMonHoc():
                    if mh.getLoai()==loai:
                       lst.append(mh)
         return sorted(lst,key = lambda x:x.getName())

         #return sorted(([gv.getDsMonHoc() for gv in self.dsgv if gv.getHoTen()==tenGiangVien and gv.getDsMonHoc().getLoai()==loai]),key = lambda x:x.getName())

gv1 = GiangVien("Phuc",2005,[MonHoc("2313","Su",30,"Chinh tri"),
                                            MonHoc("2315","Dia",27,"Chinh tri")])
gv2 = GiangVien("HoangPhuc",2004,[MonHoc("2314","Toan",28,"Kinh te"),
                                            MonHoc("2316","TiengAnh",28,"Ngoai ngu")])
k1 = Khoa("Khoa CNTT","220,TPHCM",[gv1,gv2])


print(gv1.demSoMon("Chinh tri"))
print(k1.timGiangVienDayNhieuTinChiNhat())
print(k1.thongKeMonHocTheoLoai())
print(gv1.getDsMonHoc())
print(k1.timMonHoc("HoangPhuc","Ngoai ngu"))





