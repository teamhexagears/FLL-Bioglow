if __name__ == "__main__":
    import main

from pybricks.tools import run_task, wait 

def r7(robot):
    run_task(robot.both_attachment_reset(move_speed=250, distance=44, right_speed=-100, right_power=40, left_speed=100, left_power=40))
    run_task(robot.both_attachment_turn(right_angle=24, left_angle=-10, distance=0, move_speed=500))
    run_task(robot.both_attachment_turn(right_angle=60, left_angle=-60,  move_speed=500, left_speed=500))
    robot.move(-32)
    run_task(robot.both_attachment_turn(right_angle=-30, left_angle=-0,  move_speed=500, distance=-44))