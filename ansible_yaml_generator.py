import sys
import logging
import argparse

# 1. Configure Logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

def generate_yaml(filename):
    logger.info(f"Starting YAML generation for package: '{filename}'")
    
    marker = "release-"
    logger.debug(f"Looking for marker '{marker}' in filename.")
    
    if marker not in filename:
        logger.debug(f"Pattern '{marker}' not found in filename. Cannot process.")
        return None

    try:
        # Find where "release-" starts
        start_index = filename.find(marker)
        logger.debug(f"Marker found at index: {start_index}")
        
        # Extract the gui_stub
        logger.debug(f"Extracting gui_stub from filename {filename[start_index:]}.")
        gui_stub = filename[start_index:]
        logger.debug(f"Extracted gui_stub: {gui_stub}")
        
        # Extract the version_string
        logger.debug(f"Extracting version_string from gui_stub: {len(marker)}")
        remainder = gui_stub[len(marker):]
        logger.debug(f"Remainder after marker: {remainder}")
        version_string = remainder.split('-')[0] 
        logger.debug(f"Extracted version: {version_string}")

        # Generate the YAML
        yaml_output = f"""
version_string: "{version_string}"
gui_stub: "{gui_stub}"
staging_subdir_efx: 'NA'
staging_subdir_gui: 'NA'

target:
  dirs:
    - {{ path: '{{{{ gui.install.dir}}}}/GUI_{{{{ gui.version.push }}}}/internal', mode: '0755', role: adm }} #gui
"""
        logger.info("YAML string constructed successfully.")
        return yaml_output.strip()
    except Exception as e:
        logger.exception(f"An unexpected error occurred: {e}")
        return None

# --- Execution ---
if __name__ == "__main__":
    # Initialize Argument Parser
    parser = argparse.ArgumentParser(description="Generate YAML from package name.")
    
    # Add the 'package' argument
    # required=True ensures the script fails gracefully if you forget to provide it
    parser.add_argument(
        "--package", 
        type=str, 
        required=True, 
        help="The package filename string (e.g., app-fxfx-release-26.01...)"
    )

    # Parse arguments
    args = parser.parse_args()

    # Run logic using the command line argument
    result = generate_yaml(args.package)

    with open("output.yaml", "w") as f:
        if result:
            f.write(result)
            logger.info("YAML output written to 'output.yaml'.")
        else:
            f.write("# No valid YAML could be generated from the provided package name.\n")
            logger.info("No valid YAML generated; wrote comment to 'output.yaml'.")