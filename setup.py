# read the contents of your README file
from os import path

from setuptools import find_packages, setup

this_directory = path.abspath(path.dirname(__file__))
with open(path.join(this_directory, "README.md"), encoding="utf-8") as f:
    lines = f.readlines()

# remove images from README
lines = [x for x in lines if ".png" not in x]
long_description = "".join(lines)

setup(
    name="robocasa",
    packages=[package for package in find_packages() if package.startswith("robocasa")],
    # py314 fork: no exact pins, the versions follow the environment of SparsePolicy (Python 3.14, mujoco 4, the
    # robosuite-py314 fork at 1.5.2). Teleoperation, LeRobot datasets and the speed benchmark are optional.
    install_requires=[
        "numpy",
        "numba",
        "scipy",
        "mujoco",
        "Pillow",
        "opencv-python",
        "pyyaml",
        "tqdm",
        "termcolor",
        "imageio",
        "h5py",
        "lxml",
        "gymnasium",
    ],
    extras_require={
        "teleop": ["pygame", "pynput", "hidapi"],
        "lerobot": ["lerobot==0.3.3"],
        "bench": ["tianshou==0.4.10"],
    },
    eager_resources=["*"],
    include_package_data=True,
    python_requires=">=3",
    description="RoboCasa365: A Large-Scale Simulation Framework for Training and Benchmarking Generalist Robots",
    author="Soroush Nasiriany, Sepehr Nasiriany, Abhiram Maddukuri, Yuke Zhu",
    url="https://github.com/robocasa/robocasa",
    author_email="robocasa@googlegroups.com",
    version="1.0.1",
    long_description=long_description,
    long_description_content_type="text/markdown",
)
