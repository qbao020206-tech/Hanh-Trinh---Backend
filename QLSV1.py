import pandas as pd
import os


class InvalidGPAError(Exception):
    pass
    


class Student:
    def __init__(self, s_id, name, age, gpa):
        self.s_id = s_id
        self.name = name
        self.age = age
        self.gpa = gpa

def nhap_sinh_vien():
    while True:
        try:
            s_id = input("Nhập ID (12 số): ")
            if not (s_id.isdigit() and len(s_id) == 12):
                print("ID phải là 12 chữ số!")
                continue

            name = input("Nhập tên: ")
            if any(char.isdigit() for char in name):
                print("Tên không được có số!")
                continue

            age = int(input("Nhập tuổi (>18): "))
            if age <= 18:
                print("Tuổi phải lớn hơn 18!")
                continue

            gpa = float(input("Nhập GPA (0-4): "))
            if not (0.0 <= gpa <= 4.0):
                raise InvalidGPAError("GPA sai định mức!")
            
            return Student(s_id, name, age, gpa)
        except ValueError:
            print("Vui lòng nhập số cho Tuổi và GPA!")
        except InvalidGPAError as e:
            print(f"Lỗi: {e}")

def luu_excel(danh_sach):
    
    data = [s.__dict__ for s in danh_sach]
    df = pd.DataFrame(data)
    df.to_excel("QLSV.xlsx", index=False)
    print("Đã lưu vào file QLSV.xlsx")

def main():
    ds_sv = []
    if os.path.exists("QLSV.xlsx"):
        df_old = pd.read_excel("QLSV.xlsx")
        for index, row in df_old.iterrows():
            ds_sv.append(Student(str(row['s_id']), row['name'], row['age'], row['gpa']))

    while True:
        print("\n1.Xem  2.Thêm  3.Xóa  4.Sửa  0.Thoát")
        chon = input("Chọn: ")

        if chon == '1':
            for s in ds_sv:
                print(f"ID: {s.s_id} | Tên: {s.name} | Tuổi: {s.age} | GPA: {s.gpa}")
        
        elif chon == '2':
            moi = nhap_sinh_vien()
            ds_sv.append(moi)
            luu_excel(ds_sv)

        elif chon == '3':
            id_xoa = input("Nhập ID cần xóa: ")
            ds_sv = [s for s in ds_sv if s.s_id != id_xoa]
            luu_excel(ds_sv)

        elif chon == '4':
            id_sua = input("Nhập ID cần sửa: ")
            for s in ds_sv:
                if s.s_id == id_sua:
                    moi = nhap_sinh_vien()
                    s.name, s.age, s.gpa = moi.name, moi.age, moi.gpa
                    luu_excel(ds_sv)
                    break
        
        elif chon == '0':
            break

if __name__ == "__main__":
    main()