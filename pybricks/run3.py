# team Red - M3 - Flip the Rock
# Starting position: corner

if __name__ == "__main__":
    import main

from pybricks.tools import run_task

def r3(robot):
    robot.thrust(50, speed=1000)    
    robot.move(-40, 1000)
    robot.turn(90, 800)
    robot.move(60, 500)
    robot.move(27,1000)
    robot.turn(-63)
    robot.turn(-58, 800)
    robot.turn(45, 800)
    robot.move(-90, 1000)
    robot.stop()
