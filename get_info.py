# get_info for platform

import pyopencl as cl

for platform in cl.get_platforms():
    print(f"Platform: {platform.name}")
    for device in platform.get_devices():
        print(f"  Device Name: {device.name}")
