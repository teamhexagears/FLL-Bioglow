# Team Red - M8 + M9 + M10 - Tree House
# starting position=3rd square from the left

if __name__ == "__main__":
    import main
    


from pybricks.tools import run_task

def r1(robot):
    # Reset and move to tree
    #run_task(robot.curve_move_reset(radius=700, distance=61, speed=500, right_power=60, right_speed=500))
    #robot.right_attachment_turn(-250, 6000)
    #robot.turn(-170, 800)
    #robot.move(-15, 1000)
    #robot.turn(122, 800)

    # vine
    #run_task(robot.right_attachment_reset(power=50, speed=6000))

    # platform
    #robot.move(distance=21, speed=1000)

    #new vine by bear
    #robot.right_attachment_turn(-105, 6000)

    # shake tree
    #robot.turn(15, 800)
    #robot.turn(-15, 800)

    # Go home
    #robot.move(distance=-13, speed=1000)
    #robot.right_attachment_turn(-175, 6000)
    #robot.turn(-140, 800)
    #robot.move(distance=60, speed=1000)
    #robot.stop()

# Starting position: 3rd square from the left
    # GO TO TREE 
    robot.right_attachment_reset(-200)
    run_task(robot.curve_move(radius=700, distance=78.5, speed=500, right_angle=-150, right_speed=60))
    robot.turn(-64.5, 800)
    robot.right_attachment_turn(125, 600)
    robot.move(15, 100)
    robot.right_attachment_turn(-120, 600)
    robot.move(distance=30, speed=100)
    robot.turn(15, 100)
    robot.move(-8,100, 100)