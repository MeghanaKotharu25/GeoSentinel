import argparse
from pathlib import Path
import osmnx as ox
import yaml


def main() -> None:
    parser = argparse.ArgumentParser(description="Download OSM highways for corridors.")
    parser.add_argument("--config", type=Path, default=Path("configs/corridors.yaml"))
    parser.add_argument("--out-dir", type=Path, default=Path("data/raw/osm"))
    args = parser.parse_args()

    cfg = yaml.safe_load(args.config.read_text())
    args.out_dir.mkdir(parents=True, exist_ok=True)

    custom_filter = '["highway"~"motorway|trunk|primary|secondary"]'
    for name, meta in cfg["corridors"].items():
        west, south, east, north = meta["bbox_wgs84"]
        gdf = ox.features_from_bbox(
            bbox=(west, south, east, north),
            tags={"highway": ["motorway", "trunk", "primary", "secondary"]},
        )
        out_path = args.out_dir / f"{name}_roads.geojson"
        gdf.to_file(out_path, driver="GeoJSON")
        print(f"Saved {len(gdf)} features -> {out_path}")


if __name__ == "__main__":
    main()
