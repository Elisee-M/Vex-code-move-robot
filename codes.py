def when_started1():
    drivetrain.drive_for(FORWARD, 900, MM)
    drivetrain.turn_for(RIGHT, 90, DEGREES)
    drivetrain.drive_for(FORWARD, 900, MM)
    drivetrain.turn_for(RIGHT, 180, DEGREES)
    drivetrain.drive_for(FORWARD, 1800, MM)
    drivetrain.turn_for(LEFT, 90, DEGREES)
    drivetrain.drive_for(FORWARD, 700, MM)
    drivetrain.drive_for(REVERSE, 700, MM)
    drivetrain.set_drive_velocity(90, PERCENT)
    drivetrain.drive_for(FORWARD, 1800, MM)

vr_thread(when_started1)
