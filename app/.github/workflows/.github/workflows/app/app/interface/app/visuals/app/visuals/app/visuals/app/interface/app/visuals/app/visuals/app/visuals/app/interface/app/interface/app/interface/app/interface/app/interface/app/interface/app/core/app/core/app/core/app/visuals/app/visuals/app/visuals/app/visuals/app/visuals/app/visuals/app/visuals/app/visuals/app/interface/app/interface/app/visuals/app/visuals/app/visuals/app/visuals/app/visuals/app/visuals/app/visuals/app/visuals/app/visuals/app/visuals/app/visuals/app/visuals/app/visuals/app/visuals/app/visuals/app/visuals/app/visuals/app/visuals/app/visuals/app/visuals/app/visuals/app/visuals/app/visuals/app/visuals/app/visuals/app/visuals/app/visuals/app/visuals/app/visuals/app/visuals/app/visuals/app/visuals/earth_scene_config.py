class EarthSceneConfig:
    def __init__(self):
        # Earth
        self.earth_radius = 2.0
        self.earth_rotation_speed = 5.0

        # Clouds and atmosphere
        self.cloud_radius = 2.045
        self.cloud_rotation_speed = 7.0
        self.atmosphere_radius = 2.15

        # Satellite orbit
        self.orbit_radius = 3.2
        self.orbit_inclination = 25.0
        self.satellite_speed = 12.0

        # Visual quality
        self.sphere_segments = 96
        self.sphere_rings = 64
        self.show_stars = True
        self.show_orbit = True
        self.show_coordinates = True
        self.show_clouds = True
        self.show_atmosphere = True

        # Background
        self.background_color = (
            0.005,
            0.008,
            0.025,
            1.0
        )

    def set_visibility(self, effect, enabled):
        options = {
            "stars": "show_stars",
            "orbit": "show_orbit",
            "coordinates": "show_coordinates",
            "clouds": "show_clouds",
            "atmosphere": "show_atmosphere"
        }

        attribute = options.get(effect)

        if attribute is not None:
            setattr(self, attribute, bool(enabled))

    def get_resolution(self):
        return (
            self.sphere_segments,
            self.sphere_rings
        )
