# 📘 Khóa học Python - Source code & Ghi chú

> Tổng hợp source code và ghi chú trong quá trình học Python. Mỗi file được chú thích rõ ràng để tiện tra cứu và ôn tập.

## 🗂️ Mục lục

- [Giới thiệu](#-giới-thiệu)
- [Danh sách bài học](#-danh-sách-bài-học)
- [Công nghệ & thư viện sử dụng](#-công-nghệ--thư-viện-sử-dụng)
- [Ghi chú](#-ghi-chú)

## 🌟 Giới thiệu

Repository là nơi lưu trữ toàn bộ source code thực hành trong khóa học Python trên kênh TITV. Mỗi file đều có docstring mô tả mục tiêu bài học và comment giải thích những đoạn quan trọng, giúp việc ôn tập sau này trở nên nhanh chóng.

## 📚 Danh sách bài học

#### 📄 [0_HelloWorld.py](#0_helloworldpy)

**Mô tả:** Xuat chuoi Hello, World! bang lenh print

---

#### 📄 [BT_OOP_kethua_animals.py](#bt_oop_kethua_animalspy)

**Mô tả:** Ung dung nguyen ly ke thua trong OOP cho bai tap ve dong vat

**🏗️ Các class:**

- `Animal`
  - Methods: `makeSound`, `printMe`
- `Dog`
  - Methods: `makeSound`, `kt_isTrained`
- `Cat`
  - Methods: `makeSound`, `kt_isIndoor`

---

#### 📄 [BT_OOP_ngaythangnam.py](#bt_oop_ngaythangnampy)

**Mô tả:** Xay dung class Ngay, thuoc tinh gom co: ngay, thang, nam. 

<details>
<summary>📖 Xem chi tiết docstring</summary>

```
Xay dung class Ngay, thuoc tinh gom co: ngay, thang, nam. 
Xay dung cac phuong thuc: 
1. Cho biet do la ngay thu bao nhieu trong nam; 
2. Static method: cho biet thang do co bao nhieu ngay;
3. Cho biet so ngay con lai trong nam
```

</details>

**🏗️ Các class:**

- `Ngay`
  - Methods: `soNgayCuaThang`, `ngayTrongNam`, `soNgayConLai`

---

#### 📄 [BT_UCLN.py](#bt_uclnpy)

**Mô tả:** Tim uoc chung lon nhat cua 2 so a, b. 

<details>
<summary>📖 Xem chi tiết docstring</summary>

```
Tim uoc chung lon nhat cua 2 so a, b. 
Xay dung ham: gcd(a,b) -> tra ve UCLN
```

</details>

**🔧 Các hàm chính:**

- `gcd(a, b)`

---

#### 📄 [BT_calc_tamgiac.py](#bt_calc_tamgiacpy)

**Mô tả:** Chuong trinh xac dinh 3 diem tao thanh tam giac hay khong.

<details>
<summary>📖 Xem chi tiết docstring</summary>

```
Chuong trinh xac dinh 3 diem tao thanh tam giac hay khong.
Neu co thi la tam giac gi (thuong, deu, vuong, can)?
Sau do thi tinh chu vi va dien tich tam giac
```

</details>

---

#### 📄 [BT_dec2bin.py](#bt_dec2binpy)

**Mô tả:** Chuyen doi so thap phan sang nhi phan va nguoc lai su dung vong lap while

---

#### 📄 [BT_giaiPTbac1.py](#bt_giaiptbac1py)

**Mô tả:** Chuong trinh giai phuong trinh bac nhat ax + b = 0

---

#### 📄 [BT_giaiPTbac2.py](#bt_giaiptbac2py)

**Mô tả:** Chuong trinh giai phuong trinh bac 2 ax^2+bx+c=0

---

#### 📄 [BT_list_thaotac.py](#bt_list_thaotacpy)

**Mô tả:** Nhap vao mot day (n) so tu ban phim, sau do xay dung cac ham: 

<details>
<summary>📖 Xem chi tiết docstring</summary>

```
Nhap vao mot day (n) so tu ban phim, sau do xay dung cac ham: 
1 - Nhap vao day so (n, list_number); 
2 - Xuat day so vua nhap ra man hinh (list_number); 
3 - Tinh tong cac phan tu trong day so (list_number); 
4 - Xuat cac phan tu trong day so co gia tri la so chan (list_number); 
5 - Sap xep day so theo thu tu tang dan (list_number); 
0 - Thoat chuong trinh
```

</details>

**🔧 Các hàm chính:**

- `nhap(n, list_number)`
- `xuat(list_number)`
- `tinhTong(list_number)`
- `xuatChan(list_number)`
- `sapXepTang(list_number)`

---

#### 📄 [BT_nhapxuat.py](#bt_nhapxuatpy)

**Mô tả:** Nhap/xuat co ban

---

#### 📄 [BT_rutthamtrungthuong.py](#bt_rutthamtrungthuongpy)

**Mô tả:** Xay dung chuong trinh rut tham trung thuong bang kieu du lieu set voi cac chuc nang:

<details>
<summary>📖 Xem chi tiết docstring</summary>

```
Xay dung chuong trinh rut tham trung thuong bang kieu du lieu set voi cac chuc nang:
1. Them mot so dien thoai vao thung phieu du thuong; 
2. Xoa mot so dien thoai ra khoi thung phieu du thuong; 
3. Quay so ngau nhien lay ra mot so dien thoai trung thuong
```

</details>

---

#### 📄 [BT_tratudien.py](#bt_tratudienpy)

**Mô tả:** Xay dung 1 tu dien bang kieu du lieu dictionary co cac chuc nang sau (nguoi dung lua chon chuc nang thong qua menu): 

<details>
<summary>📖 Xem chi tiết docstring</summary>

```
Xay dung 1 tu dien bang kieu du lieu dictionary co cac chuc nang sau (nguoi dung lua chon chuc nang thong qua menu): 
1 - Them mot tu vung moi (kem nghia cua tu vung) vao tu dien; 
2 - Tra cuu y nghia cua 1 tu vung; 
3 - Cap nhat y nghia cho 1 tu vung; 
4 - Cho phep nguoi dung xoa di mot tu vung trong tu dien; 
5 - Cho phep nguoi dung xoa toan bo tu vung; 
6 - Cho phep nguoi dung in ra toan bo tu vung;
7 - Cho phep nguoi dung in ra toan bo tu dien theo cau truc: "TU VUNG" : "Y NGHIA";
8 - Ket thuc chuong trinh
```

</details>

---

#### 📄 [Bien_thaotac.py](#bien_thaotacpy)

**Mô tả:** Thao tac co ban voi bien

---

#### 📄 [Dieukien_base.py](#dieukien_basepy)

**Mô tả:** Su dung cac lenh if, elif, else

---

#### 📄 [File_csdl_qlsv.py](#file_csdl_qlsvpy)

**Mô tả:** Tao table cho co so du lieu tu Python

**📦 Thư viện bên ngoài:** `sqlite3`

---

#### 📄 [File_nhapxuat.py](#file_nhapxuatpy)

**Mô tả:** Thao tac nhap xuat file .txt trong Python

---

#### 📄 [Func_base.py](#func_basepy)

**Mô tả:** Thao tac voi ham co ban

**🔧 Các hàm chính:**

- `xinChao0()`
- `xinChao(hoVaTen)`
- `xinChao2(ho, chuLot, ten)`
- `thoiKhoaBieu()`
- `tinhTong()`
- `hello()`
- `tinhTich()`

---

#### 📄 [Func_lambda_func.py](#func_lambda_funcpy)

**Mô tả:** Thao tac co ban voi lambda function

**🔧 Các hàm chính:**

- `hamMu(n)`

---

#### 📄 [Kieudulieu_base.py](#kieudulieu_basepy)

**Mô tả:** Cac luu y ve kieu du lieu trong Python

---

#### 📄 [Kieudulieu_dictionary.py](#kieudulieu_dictionarypy)

**Mô tả:** Thao tac co ban voi kieu du lieu dictionary

---

#### 📄 [Kieudulieu_epkieu.py](#kieudulieu_epkieupy)

**Mô tả:** Ep kieu trong Python

---

#### 📄 [Kieudulieu_list.py](#kieudulieu_listpy)

**Mô tả:** Dung kieu du lieu list de quan ly danh sach cac doi tuong.

<details>
<summary>📖 Xem chi tiết docstring</summary>

```
Dung kieu du lieu list de quan ly danh sach cac doi tuong.
List tuong duong voi mang trong cac ngon ngu khac
```

</details>

---

#### 📄 [Kieudulieu_set.py](#kieudulieu_setpy)

**Mô tả:** Thao tac voi kieu du lieu set

---

#### 📄 [Kieudulieu_string.py](#kieudulieu_stringpy)

**Mô tả:** Su dung kieu du lieu string bang cac thao tac co ban (noi chuoi, cat chuoi, thay the chuoi, dem chuoi con, viet hoa viet thuong chuoi)

---

#### 📄 [Kieudulieu_tupple.py](#kieudulieu_tupplepy)

**Mô tả:** Thao tac voi kieu du lieu tupple

---

#### 📄 [Loop_break_continue.py](#loop_break_continuepy)

**Mô tả:** Su dung lenh break de ngat vong lap va lenh continue de bo qua cac lan lap khong mong muon

---

#### 📄 [Loop_for.py](#loop_forpy)

**Mô tả:** Su dung vong lap for co ban

---

#### 📄 [Loop_longnhau.py](#loop_longnhaupy)

**Mô tả:** Su dung cac vong lap for long nhau de in bang cuu chuong

---

#### 📄 [Loop_while.py](#loop_whilepy)

**Mô tả:** Su dung vong while co ban: Yeu cau nguoi dung nhap vao mot con so n>0. 

<details>
<summary>📖 Xem chi tiết docstring</summary>

```
Su dung vong while co ban: Yeu cau nguoi dung nhap vao mot con so n>0. 
Neu nhap sai thi yeu cau nguòi dung nhap lai
```

</details>

---

#### 📄 [Nhap_dulieu.py](#nhap_dulieupy)

**Mô tả:** Nhap du lieu tu terminal bang lenh input

---

#### 📄 [Nhap_trycatch.py](#nhap_trycatchpy)

**Mô tả:** Su dung try-except de bat loi, yeu cau nguoi dung nhap lai du lieu hop le

---

#### 📄 [OOP_base.py](#oop_basepy)

**Mô tả:** Lap trinh huong doi tuong (OOP) co ban

**🏗️ Các class:**

- `SimpleClass`
  - Methods: `printMe`
- `SimpleClass2`
  - Methods: `hello`, `hi`

---

#### 📄 [Toan_dieukien.py](#toan_dieukienpy)

**Mô tả:** Su dung toan tu dieu kien (toan tu ba ngoi)

---

#### 📄 [Toan_math.py](#toan_mathpy)

**Mô tả:** Su dung cac ham trong thu vien math

---

#### 📄 [Toan_sohoc.py](#toan_sohocpy)

**Mô tả:** Cac phep toan so hoc co ban trong Python

---

#### 📄 [Toan_sosanh.py](#toan_sosanhpy)

**Mô tả:** Cac toan tu so sanh/logic trong Python

---

## 🛠️ Công nghệ & thư viện sử dụng

- `sqlite3`

## 📝 Ghi chú

- Các file được đặt tên theo tung **cụm chủ đề**, nên đọc theo cụm để dễ nắm bắt.
- Đầu mỗi file là **docstring tóm tắt mục tiêu bài**, giúp nắm nhanh nội dung trước khi đọc code.
- Hàm và class đều có **docstring riêng**, đảm bảo code dễ đọc lại sau thời gian dài.
- Một số bài dùng **thư viện ngoài** (`requests`, `pandas`, ...). Nếu gặp `ModuleNotFoundError`, hãy `pip install` thư viện tương ứng.
- Repo mang tính **tham khảo và học tập**, code có thể chưa tối ưu — mọi góp ý đều được hoan nghênh.

---

_Cập nhật lần cuối: 25/12/2026_