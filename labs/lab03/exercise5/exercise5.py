# Lab 03 Exercise 5: Race Overtake Detector
def find_position(checkpoint, car_number):
    return checkpoint.index(car_number)


def did_overtake(checkpoint1, checkpoint2, car1, car2):
    position1_car1 = find_position(checkpoint1, car1)
    position1_car2 = find_position(checkpoint1, car2)

    position2_car1 = find_position(checkpoint2, car1)
    position2_car2 = find_position(checkpoint2, car2)

    return position1_car1 > position1_car2 and position2_car1 < position2_car2
