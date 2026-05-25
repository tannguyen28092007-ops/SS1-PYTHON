print("=== HE THONG TIEP NHAN VA CHUAN HOA SINH HIEU ===")

patient_id = input("Nhap ma benh nhan: ")

temperature_input = input("Nhap nhiet do co the: ")
heart_rate_input = input("Nhap nhip tim: ")

temperature = float(temperature_input)
heart_rate = int(heart_rate_input)

print("\n=== THONG TIN BENH NHAN ===")
print("Ma benh nhan:", patient_id)
print("Nhiet do co the:", temperature)
print("Nhip tim:", heart_rate)

print("\n=== KIEM TRA KIEU DU LIEU ===")
print("Kieu du lieu nhiet do:", type(temperature))
print("Kieu du lieu nhip tim:", type(heart_rate))