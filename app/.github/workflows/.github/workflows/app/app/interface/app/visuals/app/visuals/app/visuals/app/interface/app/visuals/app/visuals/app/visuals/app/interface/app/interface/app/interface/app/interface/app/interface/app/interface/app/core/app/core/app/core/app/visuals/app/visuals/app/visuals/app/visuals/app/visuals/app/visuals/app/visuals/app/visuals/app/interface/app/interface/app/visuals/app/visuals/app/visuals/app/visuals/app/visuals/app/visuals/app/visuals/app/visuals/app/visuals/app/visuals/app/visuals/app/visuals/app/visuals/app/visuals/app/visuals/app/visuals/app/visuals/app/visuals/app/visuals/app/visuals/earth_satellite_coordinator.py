from app.visuals.earth_animation_controller import EarthAnimationController
from app.visuals.satellite_orbit_controller import SatelliteOrbitController


class EarthSatelliteCoordinator:
    def __init__(self):
        self.earth = EarthAnimationController()
        self.satellite = SatelliteOrbitController()

        self.elapsed_time = 0.0
        self.paused = False

    def update(self, delta_time):
        if self.paused:
            return

        dt = max(0.0, min(float(delta_time), 0.1))

        self.elapsed_time += dt

        self.earth.update(dt)
        self.satellite.update(dt)

    def get_scene_state(self):
        earth_rotation, cloud_rotation = (
            self.earth.get_rotations()
        )

        satellite_position = (
            self.satellite.get_position()
        )

        return {
            "elapsed_time": self.elapsed_time,
            "earth_rotation": earth_rotation,
            "cloud_rotation": cloud_rotation,
            "satellite_position": satellite_position
        }

    def pause(self):
        self.paused = True

    def resume(self):
        self.paused = False

    def reset(self):
        self.elapsed_time = 0.0
        self.earth.reset()
        self.satellite.reset()
        self.paused = False
