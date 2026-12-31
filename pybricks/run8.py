if __name__ == "__main__":
    import main
#starting position 2 from the bottom
from pybricks.tools import run_task, wait 

def r8(robot):
    robot.move(58, 750)
    robot.move(32,1000)
    robot.turn(-85)
    robot.turn(85)
    robot.move(-90, 1000)
    robot.stop()