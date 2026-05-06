import subprocess
import sys
from tool.backend import config

# # This matches v1.0.0 format tags.
# version_re = re.compile('.*v(\d\.\d.\d).*')
#
# Get the git current version descriptor.
# version = subprocess.check_output(["git", "describe"]).strip()
#
# # Get the version string.
# match = version_re.match(version.decode("utf-8"))
# if not match:
#     raise Exception("Error getting version identifer from git.")
#
# version_str = match.group(1)
#
# # Output.
# sys.stdout.write(version_str)


# Output.
sys.stdout.write(config.version)

