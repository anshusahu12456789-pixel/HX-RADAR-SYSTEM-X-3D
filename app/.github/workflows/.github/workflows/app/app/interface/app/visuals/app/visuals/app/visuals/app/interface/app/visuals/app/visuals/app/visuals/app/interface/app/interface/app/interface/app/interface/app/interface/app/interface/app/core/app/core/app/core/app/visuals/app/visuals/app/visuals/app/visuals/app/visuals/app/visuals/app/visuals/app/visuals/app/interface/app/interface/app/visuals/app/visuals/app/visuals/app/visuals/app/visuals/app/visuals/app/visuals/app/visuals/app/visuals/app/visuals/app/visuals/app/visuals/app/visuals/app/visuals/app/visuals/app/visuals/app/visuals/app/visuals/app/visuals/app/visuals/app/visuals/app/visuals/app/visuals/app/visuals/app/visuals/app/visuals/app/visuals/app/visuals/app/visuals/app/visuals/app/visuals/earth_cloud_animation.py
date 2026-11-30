class EarthCloudAnimation:
    def __init__(self):
        self.earth_rotation = 0.0
        self.cloud_rotation = 0.0

        self.earth_speed = 5.0
        self.cloud_speed = 7.0

        self.paused = False

    def update(self, delta_time):
        if self.paused:
            return

        self.earth_rotation = (
            self.earth_rotation
            + self.earth_speed * delta_time
        ) % 360.0

        self.cloud_rotation = (
            self.cloud_rotation
            + self.cloud_speed * delta_time
        ) % 360.0

    def set_speed(self, earth_speed, cloud_speed):
        self.earth_speed = max(0.0, float(earth_speed))
        self.cloud_speed = max(0.0, float(cloud_speed))

    def pause(self):
        self.paused = True

    def resume(self):
        self.paused = False

    def reset(self):
        self.earth_rotation = 0.0
        self.cloud_rotation = 0.0
