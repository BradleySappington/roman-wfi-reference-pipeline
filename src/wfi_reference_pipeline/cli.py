import os
import sys
from importlib.resources import files
from pathlib import Path

from wfi_reference_pipeline.constants import CONFIG_ENV_VAR, CONFIG_RESOURCE

USER_CONTROL_CONFIG_FILES = ["example_config.yml", "pipelines_config.yml"]

def main():
    """
    Installation initialization point for wfi_reference_pipeline project.
    This is designed to be run as a script from the command line.
    Its primary purpose is to:
        1.   Have the command check CONFIG_ENV_VAR and clearly report if it's missing.
        2.   Create the directory specified by CONFIG_ENV_VAR if needed, then copy selected defaults into it.  Will copy example_config.yml as config.yml.
        3.   Never overwrite existing files by default. Report which files were created or skipped.

    """
    # Raises KeyError if 'CONFIG_ENV_VAR' environment variable is missing
    try:
        config_dir = os.environ[CONFIG_ENV_VAR]
    except KeyError:
        sys.exit(f"Error: Environment variable '{CONFIG_ENV_VAR}' is missing.  Please set it to the configuration directory path and re-invoke the command.")

    try:
        config_path = Path(config_dir).expanduser()
        if not config_path.exists():
            config_path.mkdir(parents=True)
            print(f"Created configuration directory at '{config_path}'")
    except Exception as e:
        sys.exit(f"Error: Failed to create configuration directory '{config_path}'. {e}")


    config_files = files(CONFIG_RESOURCE)
    for config_file in config_files.iterdir():
        if config_file.name not in USER_CONTROL_CONFIG_FILES:
            continue
        if config_file.name == "example_config.yml":
            dest_file_name = "config.yml"
        else:
            dest_file_name = config_file.name
        dest_file = config_path / dest_file_name
        if not dest_file.exists():
            with open(dest_file, "wb") as f:
                f.write(config_file.read_bytes())
            print(f"Created configuration file '{dest_file}' - Please edit as needed.")
        else:
            print(f"Skipped existing configuration file '{dest_file}'")
    print("Configuration initialization complete.")