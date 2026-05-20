print("=== HE THONG GUI EMAIL THUONG TET ===")

for employee_number in range(1, 4):
    print("\n--- Dang xu ly nhan vien so", employee_number, "---")

    working_days = int(input("Nhap so ngay cong trong thang: "))
    if working_days == 0:
        print("CANH BAO: Nhan vien nghi ca thang. Khong xet duyet thuong.")
        continue
    bonus_amount = working_days * 200000
    print("Da gui Email: Chuc mung nhan duoc", bonus_amount, "VND tien thuong!")
print("\nDa hoan tat qua trinh duyet thuong cho 3 nhan vien.")


#continue giup bo qua cac lenh ben duoi trong vong lap
#Neu working_days = 0 thi chi hien canh bao
#He thong khong tinh thuong va khong gui email
#Neu working_days > 0 thi van tinh thuong binh thuong