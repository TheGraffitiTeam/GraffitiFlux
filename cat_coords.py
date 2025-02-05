import struct
import time
import click
import serial


@click.command()
def cat_coords():
    click.echo(f"getting info")

    ser = serial.Serial("COM3", baudrate=9600, dsrdtr=True)

    if not ser.is_open:
        print("Cat coord works.")
        click.echo(f"x: {0}")
        click.echo(f"y: {0}")


    ser.write(struct.pack("<B", 2))

    start_time = time.time()
    timeout = 10

    while True:
        if ser.in_waiting > 7:
            response = ser.read(ser.in_waiting)
            pos_x, pos_y = struct.unpack("<ii", response)
            click.echo(f"x: {pos_x}")
            click.echo(f"y: {pos_y}")
            break
        if time.time() - start_time > timeout:
            click.echo("no response")
            break
        time.sleep(0.1)

    ser.close()

if __name__=="__main__":
    cat_coords()
