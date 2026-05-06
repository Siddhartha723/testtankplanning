import subprocess
import uuid
import sys
from tool.backend import config
ARLA_NAMESPACE = uuid.UUID("12912AB0-3A17-53FE-A1EF-A56646CEBC22")  # from package.wxs.


# # Get the git current version descriptor.
# version = subprocess.check_output(["git", "describe"]).strip()

# Get the git current version descriptor.
version = config.version

# Generate a unique hash combining our ARLA namespace and the Git version info.
# hash = uuid.uuid3(ARLA_NAMESPACE, version.decode('utf-8'))
hash = uuid.uuid3(ARLA_NAMESPACE, version)

# Output.
sys.stdout.write(str(hash))

