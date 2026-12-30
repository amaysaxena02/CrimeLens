from pathlib import Path

# Project root directory
ROOT = Path(__file__).resolve().parent

FOLDERS = [
    # Existing dataset structure
    "Sentrion_data/Annotations",
    "Sentrion_data/exploration_results",
    "Sentrion_data/Raw/Fighting",
    "Sentrion_data/Raw/Normal",
    "Sentrion_data/Raw/Processed",
    "Sentrion_data/Raw/RoadAccidents",
    "Sentrion_data/Raw/Shooting",
    "Sentrion_data/Raw/Stealing",
    "Sentrion_data/Raw/Vandalism",
    "Sentrion_data/Splits",

    # Jupyter notebooks
    "notebooks",

    # Source code
    "src/data",
    "src/models",
    "src/training",
    "src/inference",
    "src/utils",

    # Model checkpoints
    "checkpoints/cnn_lstm",
    "checkpoints/r2plus1d",

    # Configuration
    "configs",

    # Generated outputs
    "outputs/plots",
    "outputs/metrics",
    "outputs/predictions",
    "outputs/incident_clips",
    "outputs/reports",

    # Training logs
    "logs/tensorboard",

    # Application
    "backend/routes",
    "backend/services",
    "frontend",

    # Testing and documentation
    "tests",
    "docs",
]

PACKAGES = [
    "src",
    "src/data",
    "src/models",
    "src/training",
    "src/inference",
    "src/utils",
    "backend",
    "backend/routes",
    "backend/services",
]


def main():
    for folder in FOLDERS:
        path = ROOT / folder
        existed = path.is_dir()
        path.mkdir(parents=True, exist_ok=True)

        if existed:
            print(f"EXISTS  {folder}/")
        else:
            print(f"CREATED {folder}/")

    for package in PACKAGES:
        path = ROOT / package / "__init__.py"

        if not path.exists():
            path.touch(exist_ok=False)
            print(f"CREATED {path.relative_to(ROOT)}")

    print("\nProject structure ready!")
    print(f"Project location: {ROOT}")
    print("Existing files and folders were not modified.")


if __name__ == "__main__":
    main()