if __name__ == "__main__":
    import main

from pybricks.tools import run_task, wait 

def r7(robot):
    run_task(robot.both_attachment_turn(right_angle=24, left_angle=0, distance=44, move_speed=700))
    run_task(robot.both_attachment_turn(right_angle=60, left_angle=-60,  move_speed=700, left_speed=500))
    run_task(robot.both_attachment_turn(right_angle=-28, left_angle=-0,  move_speed=700, distance=-44))