class EarthSceneEffects:
    def __init__(
        self,
        starfield=None,
        cloud_layer=None,
        atmosphere=None,
        coordinate_grid=None,
        orbit_path=None,
        tracking_marker=None
    ):
        self.starfield = starfield
        self.cloud_layer = cloud_layer
        self.atmosphere = atmosphere
        self.coordinate_grid = coordinate_grid
        self.orbit_path = orbit_path
        self.tracking_marker = tracking_marker

    def initialize(self):
        if self.starfield:
            self.starfield.initialize()

        if self.cloud_layer:
            self.cloud_layer.initialize()

        if self.atmosphere:
            self.atmosphere.initialize()

    def update(self, delta_time, satellite_position=None):
        if self.starfield:
            self.starfield.update(delta_time)

        if self.cloud_layer:
            self.cloud_layer.update(delta_time)

        if self.atmosphere:
            self.atmosphere.update(delta_time)

        if self.tracking_marker:
            if satellite_position is not None:
                self.tracking_marker.update(
                    delta_time,
                    satellite_position
                )

    def draw_background(self):
        if self.starfield:
            self.starfield.draw()

    def draw_orbital_effects(self):
        if self.orbit_path:
            self.orbit_path.draw()

        if self.tracking_marker:
            self.tracking_marker.draw()

    def draw_foreground(self):
        if self.cloud_layer:
            self.cloud_layer.draw()

        if self.atmosphere:
            self.atmosphere.draw()

        if self.coordinate_grid:
            self.coordinate_grid.draw()

    def cleanup(self):
        for component in (
            self.cloud_layer,
            self.atmosphere,
            self.starfield
        ):
            if component and hasattr(component, "cleanup"):
                component.cleanup()
