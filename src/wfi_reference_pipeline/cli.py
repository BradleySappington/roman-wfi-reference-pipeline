import os
import sys
from pathlib import Path

from wfi_reference_pipeline.constants import CONFIG_ENV_VAR


def main():
    """
    Installation initialization point for wfi_reference_pipeline project.
    This is designed to be run as a script from the command line.
    Its primary purpose is to:
        1.   Have the command check CONFIG_ENV_VAR and clearly report if it's missing.
        2.   Create the directory specified by CONFIG_ENV_VAR if needed, then copy selected defaults into it.  Will copy example_config.yml as config.yml.
        3.   Never overwrite existing files by default. Report which files were created or skipped.
        4.   Tell the user which values need editing, and document how to run the command after installation.

    """
    # Raises KeyError if 'CONFIG_ENV_VAR' environment variable is missing
    try:
        config_dir = os.environ[CONFIG_ENV_VAR]
    except KeyError:
        sys.exit(f"Error: Environment variable '{CONFIG_ENV_VAR}' is missing.  Please set it to the configuration directory path and re-invoke the command.")

    config_path = Path(config_dir)
    if not config_path.exists():
        config_path.mkdir(parents=True)
        print(f"Created configuration directory at '{config_path}'")

