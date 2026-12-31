if __name__ == "__main__":
    import main
#starting position 2 from the bottom
from pybricks.tools import run_task, wait 

def r8(robot):
    robot.move(60, 750)
    robot.move(30,1000)
    robot.turn(-60)
    robot.turn(60)
    robot.move(-90, 1000)
    robot.stop()