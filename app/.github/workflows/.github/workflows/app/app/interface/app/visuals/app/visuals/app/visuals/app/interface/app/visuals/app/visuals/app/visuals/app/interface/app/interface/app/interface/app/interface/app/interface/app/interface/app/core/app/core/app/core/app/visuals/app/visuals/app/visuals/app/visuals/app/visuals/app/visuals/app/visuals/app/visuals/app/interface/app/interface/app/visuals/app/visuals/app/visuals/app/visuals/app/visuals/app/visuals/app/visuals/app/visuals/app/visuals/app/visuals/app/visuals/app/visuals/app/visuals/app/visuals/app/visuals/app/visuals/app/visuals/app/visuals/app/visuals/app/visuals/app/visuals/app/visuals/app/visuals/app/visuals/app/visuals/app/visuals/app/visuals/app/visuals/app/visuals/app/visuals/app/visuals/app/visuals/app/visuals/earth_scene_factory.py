from app.visuals.earth_scene_config import EarthSceneConfig
from app.visuals.starfield_renderer import StarfieldRenderer
from app.visuals.cloud_layer_controller import CloudLayerController
from app.visuals.atmosphere_glow_renderer import AtmosphereGlowRenderer
from app.visuals.orbit_path_renderer import OrbitPathRenderer
from app.visuals.satellite_tracking_marker import SatelliteTrackingMarker
from app.visuals.earth_coordinate_grid import EarthCoordinateGrid
from app.visuals.earth_scene_effects import EarthSceneEffects


class EarthSceneFactory:
    def __init__(self):
        self.config = EarthSceneConfig()
        self.effects = None

    def create(self):
        config = self.config

        starfield = (
            StarfieldRenderer()
            if config.show_stars else None
        )

        cloud_layer = (
            CloudLayerController()
            if config.show_clouds else None
        )

        atmosphere = (
            AtmosphereGlowRenderer(config.earth_radius)
            if config.show_atmosphere else None
        )

        orbit_path = (
            OrbitPathRenderer(
                config.orbit_radius,
                config.orbit_inclination
            )
            if config.show_orbit else None
        )

        tracking_marker = SatelliteTrackingMarker()

        coordinate_grid = (
            EarthCoordinateGrid()
            if config.show_coordinates else None
        )

        self.effects = EarthSceneEffects(
            starfield=starfield,
            cloud_layer=cloud_layer,
            atmosphere=atmosphere,
            coordinate_grid=coordinate_grid,
            orbit_path=orbit_path,
            tracking_marker=tracking_marker
        )

        return self.effects
