import struct
import time
import click
import serial


@click.command()
def cat_coords():
    click.echo(f"getting info")

    ser = serial.Serial("COM3", baudrate=9600, dsrdtr=True)

    ser.write(struct.pack("<B", 2))

    start_time = time.time()
    timeout = 5

    while True:
        if ser.in_waiting > 0:
            response = ser.read(ser.in_waiting).decode()
            click.echo(response)
            break
        if time.time() - start_time > timeout:
            click.echo("no response")
            break
        time.sleep(0.1)

    ser.close()

if __name__=="__main__":
    cat_coords()
