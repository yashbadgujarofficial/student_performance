from setuptools import find_packages,setup
from typing import List

def get_requirement(file_path:str)->list[str]:
    requirenment = []
    with open(file_path) as fp:
        requirenment = fp.readlines()
        requirenment = [req.replace('\n'," ") for req in requirenment]
        if "-e ." in requirenment:
            requirenment.remove("-e .")
    return requirenment
setup(
    name="Student Performance Student",
    version="0.0.1",
    author="Yash Badgujar",
    author_email="yashbadgujarofficial@gmail.com",
    packages=find_packages(),
    install_requires=get_requirement('requirements.txt')
)