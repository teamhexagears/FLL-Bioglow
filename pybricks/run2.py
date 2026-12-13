# Team Red M2 + M5 - Exploding Seeds
# Driving base starting  position: Four squares from the right

if __name__ == "__main__":
    import main
from pybricks.tools import run_task

def r2(robot):
    run_task(robot.both_attachment_reset(distance=78, move_speed=1000, left_power=40, left_speed=50, right_power=40, right_speed=300))
    robot.right_attachment_turn(-100, speed=2000)
    robot.right_attachment_turn(65, speed=400)
    robot.right_attachment_turn(-225, speed=3000)
    run_task(robot.both_attachment_reset(distance=-69, move_speed=1000, left_power=40, left_speed=50, right_power=40, right_speed=300 ))
    robot.turn(49, speed=300)
    robot.move(40, speed=1000)
    run_task(robot.both_attachment_turn( left_angle=-85, right_angle=-0, distance=-30))
    run_task(robot.curve_move(radius=-300, distance=-25))
    robot.stop()