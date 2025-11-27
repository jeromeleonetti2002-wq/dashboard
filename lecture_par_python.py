import serial

ser = serial.Serial("COM3",115200)

while True : 
    line = ser.readline().decode().strip() 
    if not line:
        continue

    parts = line.split(";")
    parts = [p for p in parts if p]

    values = [float(p) for p in parts]
    print(values)