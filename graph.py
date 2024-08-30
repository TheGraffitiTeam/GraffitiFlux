import click
import json
from graph_util import tensorize


current_x = 0.0
current_y = 0.0


def run_homing_routine():
    # Do calibration to 0,0 origin point
    current_x = 0.0
    current_y = 0.0


@click.command()
@click.option("--data", default="", help="coordinates for graffiti")
def graph(data):
    # data is passed as json. example: {"coordinates": [0.1, 0.2, 3.4, 3.8]}
    data_dict = json.loads(data)
    coordinates = data_dict["coordinates"]

    # Check if data is complete
    if len(coordinates)%4 != 0:
        raise click.ClickException("Data unfinished")  
    
    lines = tensorize(coordinates)

    # Homing to initial 0,0 origin point
    run_homing_routine()

    for line in lines:
        x1, y1, x2, y2 = line
        # Follow the algorithm document
        


if __name__=="__main__":
    graph()