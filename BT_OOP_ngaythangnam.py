""" Xay dung class Ngay, thuoc tinh gom co: ngay, thang, nam. 
Xay dung cac phuong thuc: 
1. Cho biet do la ngay thu bao nhieu trong nam; 
2. Static method: cho biet thang do co bao nhieu ngay;
3. Cho biet so ngay con lai trong nam """

class Ngay:

    # Constructor
    def __init__(self, ngay, thang, nam):
        self.ngay = ngay
        self.thang = thang
        self.nam = nam

    @staticmethod
    def soNgayCuaThang(thang, nam):
        if thang in [1, 3, 5, 7, 8, 10, 12]:
            return 31
        elif thang in [4, 6, 9, 11]:
            return 30
        elif thang == 2:
            # Kiem tra nam nhuan
            if (nam % 4 == 0 and nam % 100 != 0) or (nam % 400 == 0):
                return 29
            else:
                return 28

    def ngayTrongNam(self):
        gt_ngayTrongNam = 0
        for i in range(1, self.thang):
            gt_ngayTrongNam += Ngay.soNgayCuaThang(i, self.nam)
        gt_ngayTrongNam += self.ngay    
        return gt_ngayTrongNam    

    def soNgayConLai(self):
        tong_ngayTrongNam = 366 if ((self.nam % 4 == 0 and self.nam % 100 != 0) or (self.nam % 400 == 0)) else 365
        return tong_ngayTrongNam - self.ngayTrongNam()

ngayA = Ngay(15, 3, 2022)
print(f"Day la ngay thu {ngayA.ngayTrongNam()} trong nam")

ngayB = Ngay(15, 1, 2022)
print(f"Day la ngay thu {ngayB.ngayTrongNam()} trong nam")

ngayC = Ngay(23, 12, 2026)
print(f"Day la ngay thu {ngayC.ngayTrongNam()} trong nam")
print(f"So ngay con lai trong nam: {ngayC.soNgayConLai()}")