# 📘 Khoa hoc Python - Source code & Ghi chu

> Tong hop source code va ghi chu trong qua trinh hoc Python. Moi file duoc chu thich ro rang de tien tra cuu va on tap.

## 🗂️ Muc luc

- [Gioi thieu](#-gioi-thieu)
- [Danh sach bai hoc](#-danh-sach-bai-hoc)
- [Cong nghe & thu vien su dung](#-cong-nghe--thu-vien-su-dung)
- [Ghi chu](#-ghi-chu)

## 🌟 Gioi thieu

Repository la noi luu tru toan bo source code thuc hanh trong khoa hoc tu kenh TITV. Moi file deu co phan mo ta o dau de giai thich tong quat toan bo code va comment giai thich nhung doan quan trong, giup viec on tap sau nay tro nen nhanh chong.

## 📚 Danh sach bai hoc

#### 📄 [0_HelloWorld.py](#0_helloworldpy)

**Mo ta:** Xuat chuoi Hello, World! bang lenh print

---

#### 📄 [BT_OOP_kethua_animals.py](#bt_oop_kethua_animalspy)

**Mo ta:** Ung dung nguyen ly ke thua trong OOP cho bai tap ve dong vat

**🏗️ Cac class:**

- `Animal`
  - Methods: `makeSound`, `printMe`
- `Dog`
  - Methods: `makeSound`, `kt_isTrained`
- `Cat`
  - Methods: `makeSound`, `kt_isIndoor`

---

#### 📄 [BT_OOP_ngaythangnam.py](#bt_oop_ngaythangnampy)

**Mo ta:** Xay dung class Ngay, thuoc tinh gom co: ngay, thang, nam. 

<details>
<summary>📖 Xem chi tiet docstring</summary>

```
Xay dung class Ngay, thuoc tinh gom co: ngay, thang, nam. 
Xay dung cac phuong thuc: 
1. Cho biet do la ngay thu bao nhieu trong nam; 
2. Static method: cho biet thang do co bao nhieu ngay;
3. Cho biet so ngay con lai trong nam
```

</details>

**🏗️ Cac class:**

- `Ngay`
  - Methods: `soNgayCuaThang`, `ngayTrongNam`, `soNgayConLai`

---

#### 📄 [BT_UCLN.py](#bt_uclnpy)

**Mo ta:** Tim uoc chung lon nhat cua 2 so a, b. 

<details>
<summary>📖 Xem chi tiet docstring</summary>

```
Tim uoc chung lon nhat cua 2 so a, b. 
Xay dung ham: gcd(a,b) -> tra ve UCLN
```

</details>

**🔧 Cac ham chinh:**

- `gcd(a, b)`

---

#### 📄 [BT_calc_tamgiac.py](#bt_calc_tamgiacpy)

**Mo ta:** Chuong trinh xac dinh 3 diem tao thanh tam giac hay khong.

<details>
<summary>📖 Xem chi tiet docstring</summary>

```
Chuong trinh xac dinh 3 diem tao thanh tam giac hay khong.
Neu co thi la tam giac gi (thuong, deu, vuong, can)?
Sau do thi tinh chu vi va dien tich tam giac
```

</details>

---

#### 📄 [BT_dec2bin.py](#bt_dec2binpy)

**Mo ta:** Chuyen doi so thap phan sang nhi phan va nguoc lai su dung vong lap while

---

#### 📄 [BT_giaiPTbac1.py](#bt_giaiptbac1py)

**Mo ta:** Chuong trinh giai phuong trinh bac nhat ax + b = 0

---

#### 📄 [BT_giaiPTbac2.py](#bt_giaiptbac2py)

**Mo ta:** Chuong trinh giai phuong trinh bac 2 ax^2+bx+c=0

---

#### 📄 [BT_list_thaotac.py](#bt_list_thaotacpy)

**Mo ta:** Nhap vao mot day (n) so tu ban phim, sau do xay dung cac ham: 

<details>
<summary>📖 Xem chi tiet docstring</summary>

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

**🔧 Cac ham chinh:**

- `nhap(n, list_number)`
- `xuat(list_number)`
- `tinhTong(list_number)`
- `xuatChan(list_number)`
- `sapXepTang(list_number)`

---

#### 📄 [BT_nhapxuat.py](#bt_nhapxuatpy)

**Mo ta:** Nhap/xuat co ban

---

#### 📄 [BT_rutthamtrungthuong.py](#bt_rutthamtrungthuongpy)

**Mo ta:** Xay dung chuong trinh rut tham trung thuong bang kieu du lieu set voi cac chuc nang:

<details>
<summary>📖 Xem chi tiet docstring</summary>

```
Xay dung chuong trinh rut tham trung thuong bang kieu du lieu set voi cac chuc nang:
1. Them mot so dien thoai vao thung phieu du thuong; 
2. Xoa mot so dien thoai ra khoi thung phieu du thuong; 
3. Quay so ngau nhien lay ra mot so dien thoai trung thuong
```

</details>

---

#### 📄 [BT_tratudien.py](#bt_tratudienpy)

**Mo ta:** Xay dung 1 tu dien bang kieu du lieu dictionary co cac chuc nang sau (nguoi dung lua chon chuc nang thong qua menu): 

<details>
<summary>📖 Xem chi tiet docstring</summary>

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

**Mo ta:** Thao tac co ban voi bien

---

#### 📄 [Dieukien_base.py](#dieukien_basepy)

**Mo ta:** Su dung cac lenh if, elif, else

---

#### 📄 [File_csdl_qlsv.py](#file_csdl_qlsvpy)

**Mo ta:** Tao table cho co so du lieu tu Python

**📦 Thu vien ben ngoai:** `sqlite3`

---

#### 📄 [File_nhapxuat.py](#file_nhapxuatpy)

**Mo ta:** Thao tac nhap xuat file .txt trong Python

---

#### 📄 [Func_base.py](#func_basepy)

**Mo ta:** Thao tac voi ham co ban

**🔧 Cac ham chinh:**

- `xinChao0()`
- `xinChao(hoVaTen)`
- `xinChao2(ho, chuLot, ten)`
- `thoiKhoaBieu()`
- `tinhTong()`
- `hello()`
- `tinhTich()`

---

#### 📄 [Func_lambda_func.py](#func_lambda_funcpy)

**Mo ta:** Thao tac co ban voi lambda function

**🔧 Cac ham chinh:**

- `hamMu(n)`

---

#### 📄 [Kieudulieu_base.py](#kieudulieu_basepy)

**Mo ta:** Cac luu y ve kieu du lieu trong Python

---

#### 📄 [Kieudulieu_dictionary.py](#kieudulieu_dictionarypy)

**Mo ta:** Thao tac co ban voi kieu du lieu dictionary

---

#### 📄 [Kieudulieu_epkieu.py](#kieudulieu_epkieupy)

**Mo ta:** Ep kieu trong Python

---

#### 📄 [Kieudulieu_list.py](#kieudulieu_listpy)

**Mo ta:** Dung kieu du lieu list de quan ly danh sach cac doi tuong.

<details>
<summary>📖 Xem chi tiet docstring</summary>

```
Dung kieu du lieu list de quan ly danh sach cac doi tuong.
List tuong duong voi mang trong cac ngon ngu khac
```

</details>

---

#### 📄 [Kieudulieu_set.py](#kieudulieu_setpy)

**Mo ta:** Thao tac voi kieu du lieu set

---

#### 📄 [Kieudulieu_string.py](#kieudulieu_stringpy)

**Mo ta:** Su dung kieu du lieu string bang cac thao tac co ban (noi chuoi, cat chuoi, thay the chuoi, dem chuoi con, viet hoa viet thuong chuoi)

---

#### 📄 [Kieudulieu_tupple.py](#kieudulieu_tupplepy)

**Mo ta:** Thao tac voi kieu du lieu tupple

---

#### 📄 [Loop_break_continue.py](#loop_break_continuepy)

**Mo ta:** Su dung lenh break de ngat vong lap va lenh continue de bo qua cac lan lap khong mong muon

---

#### 📄 [Loop_for.py](#loop_forpy)

**Mo ta:** Su dung vong lap for co ban

---

#### 📄 [Loop_longnhau.py](#loop_longnhaupy)

**Mo ta:** Su dung cac vong lap for long nhau de in bang cuu chuong

---

#### 📄 [Loop_while.py](#loop_whilepy)

**Mo ta:** Su dung vong while co ban: Yeu cau nguoi dung nhap vao mot con so n>0. 

<details>
<summary>📖 Xem chi tiet docstring</summary>

```
Su dung vong while co ban: Yeu cau nguoi dung nhap vao mot con so n>0. 
Neu nhap sai thi yeu cau nguòi dung nhap lai
```

</details>

---

#### 📄 [Nhap_dulieu.py](#nhap_dulieupy)

**Mo ta:** Nhap du lieu tu terminal bang lenh input

---

#### 📄 [Nhap_trycatch.py](#nhap_trycatchpy)

**Mo ta:** Su dung try-except de bat loi, yeu cau nguoi dung nhap lai du lieu hop le

---

#### 📄 [OOP_base.py](#oop_basepy)

**Mo ta:** Lap trinh huong doi tuong (OOP) co ban

**🏗️ Cac class:**

- `SimpleClass`
  - Methods: `printMe`
- `SimpleClass2`
  - Methods: `hello`, `hi`

---

#### 📄 [Toan_dieukien.py](#toan_dieukienpy)

**Mo ta:** Su dung toan tu dieu kien (toan tu ba ngoi)

---

#### 📄 [Toan_math.py](#toan_mathpy)

**Mo ta:** Su dung cac ham trong thu vien math

---

#### 📄 [Toan_sohoc.py](#toan_sohocpy)

**Mo ta:** Cac phep toan so hoc co ban trong Python

---

#### 📄 [Toan_sosanh.py](#toan_sosanhpy)

**Mo ta:** Cac toan tu so sanh/logic trong Python

---

## 🛠️ Cong nghe & thu vien su dung

- `sqlite3`

## 📝 Ghi chu

- Cac file duoc dat ten theo dung **cung chu de**, nen doc theo tung chu de de de nam bat kien thuc.
- Dau moi file la **docstring tom tat muc tieu bai**, giup nam nhanh noi dung truoc khi doc code.
- Ham va class deu co **docstring rieng**, dam bao code de doc lai sau thoi gian dai.
- Mot so bai dung **thu vien ngoai** (`requests`, `pandas`, ...). Neu gap `ModuleNotFoundError`, hay `pip install` thu vien tuong ung.
- Repo mang tinh **tham khao va hoc tap**, code co the chua toi uu — moi gop y deu duoc hoan nghenh.

---

_Cap nhat lan cuoi: 25/12/2026_