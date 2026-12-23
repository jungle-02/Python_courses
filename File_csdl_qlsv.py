""" Tao table cho co so du lieu tu Python """

# Ket noi database
import sqlite3

# Tao ket noi den CSDL
conn = sqlite3.connect('File_csdl_qlsv.db')
print(conn)

# Tao thong tin ve lop hoc
# Tao table
c = conn.cursor()

# Xoa table neu nhu da ton tai
c.execute("DROP TABLE IF EXISTS lop_hoc")

# Tao moi table
sql = """ 
    CREATE TABLE lop_hoc (
        ma_lop varchar(50) NOT NULL PRIMARY KEY,
        ten_lop varchar(255) NULL DEFAULT NULL
    )
"""
c.execute(sql)

# Insert du lieu vao table
sql = """ 
    INSERT INTO lop_hoc(ma_lop, ten_lop)
    VALUES 
        ("Python", "Lap trinh Python"),
        ("JSP", "Lap trinh JSP")
 """
c.execute(sql)
# Phai commit moi dua duoc du lieu moi vao database
conn.commit()

# Tao thong tin ve sinh vien
# Tao table
c = conn.cursor()

# Xoa table neu nhu da ton tai
c.execute("DROP TABLE IF EXISTS sinh_vien")

# Tao moi table
# ma_lop la khoa ngoai tham chieu den lop_hoc(ma_lop)
sql = """ 
    CREATE TABLE sinh_vien (
        masv varchar(50) NOT NULL PRIMARY KEY,
        hovaten varchar(255) NULL DEFAULT NULL,
        ngaysinh date NULL DEFAULT NULL,
        ma_lop varchar(255) NOT NULL,
        FOREIGN KEY (ma_lop) REFERENCES lop_hoc(ma_lop)
    )
"""
c.execute(sql)

# Insert du lieu vao table
sql = """ 
    INSERT INTO sinh_vien(masv, hovaten, ngaysinh, ma_lop)
    VALUES 
        ("S01", "Nguyen Van A", "1990-01-15", "Python"),
        ("S02", "Tran Thi B", "1991-02-02", "JSP"),
        ("S03", "Le Van C", "1992-03-03", "Python"),
        ("S04", "Pham Thi D", "1993-04-04", "JSP")
 """
c.execute(sql)
# Phai commit moi dua duoc du lieu moi vao database
conn.commit()





