if __name__ == "__main__":
    import main
#starting position 1 from the bottom
from pybricks.tools import run_task, wait 

def r8(robot):
    robot.move(58, 750)
    robot.move(27,1000)
    robot.turn(-30)
    robot.move(7.5)
    robot.turn(-55, 850)
    robot.turn(55)
    robot.move(-7.5)
    robot.turn(30)
    robot.move(-90, 1000)
    robot.stop()