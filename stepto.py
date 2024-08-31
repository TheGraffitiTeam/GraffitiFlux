import struct
import click
import serial
import time

@click.command()
@click.argument("x", type=int)
@click.argument("y", type=int)
def stepto(x, y):   
    click.echo(f"going to ({x}, {y})")

    ser = serial.Serial("COM3", baudrate=9600, dsrdtr=True)

    payload = struct.pack("<Bii", 1, x, y)

    ser.write(payload)
    ser.close()

if __name__=="__main__":
    stepto()
