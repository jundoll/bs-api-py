# load modules
from dataclasses import dataclass


# definition class
@dataclass(frozen=True)
class Device:

    hmd: str
    controllerLeft: str
    controllerRight: str


# definition function
def gen(response):

    if response is not None:
        instance = Device(
            hmd=response.get('hmd'),
            controllerLeft=response.get('controllerLeft'),
            controllerRight=response.get('controllerRight')
        )
        return instance


def gen_list(response):
    if response is None:
        return []
    return [gen(v) for v in response]
