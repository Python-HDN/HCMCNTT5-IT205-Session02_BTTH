from datetime import date
def main ():
    name = input ("Nhập tên bệnh nhân: ")
    year = int (input ("Nhập năm sinh: "))
    date_in_sick = int (input ("Nhập số ngày bệnh: "))
    temperature = float (input ("Nhập nhiệt độ: "))
    price = int (input ("Nhập chi phí khám:"))
    if name.strip() and (year > 1900 and year < 2027) and date_in_sick >= 0 and (temperature > 30 and temperature <45) and price >0:
        print("Bệnh nhân tên: {} có năm sinh {}. Bị bệnh {} ngày với thân nhiệt {} độ C. Chi phí khám phải trả là: {}".format(name,year,date_in_sick,temperature,price))
        age = date.today().year - year
        print ("Bệnh nhân có số tuổi là: {}".format(age))
        fees = price *0.1
        print ("Phụ phí khám: {}".format(fees))
        print ("Tổng chi phí khám: {}".format(price+fees))
        if temperature > 38:
            if date_in_sick > 3:
                status = "Nguy hiểm"
                print (status)
                return
            status = "Sốt cao"
            print(status)
        elif temperature > 37.5:
            status = "Sốt nhẹ"
            print (Status)
        else:
            Status = "Bình thường"
            print (Status) 
        if status == "Nguy hiểm":
            if age > 60:
                print ("Cấp cứu")
            else:
                print ("Ưu tiên cao")
        else:
            print ("Bình thường")
        if price > 500000: 
            print ("Chi phí cao")
        else:
            print ("Chi phí bình thường")
    else:
        print ("Thông tin bị sai")
if __name__ == "__main__":
    main()