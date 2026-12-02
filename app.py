
import os
import platform

name = os.environ.get("NAME", "stranger")
print(f"Hello, {name}! I run on Python {platform.python_version()}.")
