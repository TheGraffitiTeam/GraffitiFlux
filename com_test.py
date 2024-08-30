import struct
import serial


ser = serial.Serial("COM3", baudrate=9600, dsrdtr=True)

payload = struct.pack("<Bff", 1, 3.14, 3.16)
print(payload)

ser.write(payload)
ser.close()
