from backend.services.argo_loader import ArgoLoader
from backend.services.metadata_service import MetadataExtractor
from backend.database.connection import SessionLocal
from backend.database.crud import upsert_float_metadata


DATA_PATH = "data/netcdf/historical/indian_ocean_float"
OCEAN_NAME = "Indian Ocean"


def ingest_all_floats():
    loader = ArgoLoader(DATA_PATH)
    db = SessionLocal()

    float_ids = loader.list_available_floats()

    for fid in float_ids:
        try:
            profile_ds = loader.load_profile(fid)
            trajectory_ds = loader.load_trajectory(fid)

            metadata = MetadataExtractor.extract(
                profile_ds=profile_ds,
                float_id=fid,
                ocean=OCEAN_NAME,
                has_trajectory=trajectory_ds is not None
            )

            upsert_float_metadata(db, metadata)
            print(f"[OK] Metadata inserted for float {fid}")

        except Exception as e:
            print(f"[ERROR] Float {fid}: {e}")

    db.close()


if __name__ == "__main__":
    ingest_all_floats()
