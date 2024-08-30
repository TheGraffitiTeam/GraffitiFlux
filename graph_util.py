
def tensorize(coordinates):
    point_count = len(coordinates) 
    tensor = []

    if point_count%4 != 0:
        raise Exception("Coordinates must be divisable by 4 to tensorize")

    # Storing as:
    #   [
    #       [[ x1, y1 ], [ x2, y2 ]],
    #       [[ x3, y3 ], [ x4, y4 ]],
    #           ....        ....
    #   ]
    for each in range(0, point_count, 4):
        tensor.append([[coordinates[each], coordinates[each+1]], [coordinates[each+2], coordinates[each+3]]])
    
    return tensor
