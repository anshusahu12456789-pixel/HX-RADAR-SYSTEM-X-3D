class EarthAnimationController:
    def __init__(self):
        self.rotation = 0.0
        self.cloud_rotation = 0.0

        self.earth_speed = 3.0
        self.cloud_speed = 2.0

        self.paused = False

    def update(self, delta_time):
        if self.paused:
            return

        self.rotation = (
            self.rotation + self.earth_speed * delta_time
        ) % 360.0

        self.cloud_rotation = (
            self.cloud_rotation + self.cloud_speed * delta_time
        ) % 360.0

    def get_rotations(self):
        return self.rotation, self.cloud_rotation

    def set_earth_speed(self, speed):
        self.earth_speed = float(speed)

    def set_cloud_speed(self, speed):
        self.cloud_speed = float(speed)

    def pause(self):
        self.paused = True

    def resume(self):
        self.paused = False

    def reset(self):
        self.rotation = 0.0
        self.cloud_rotation = 0.0
        self.paused = False
