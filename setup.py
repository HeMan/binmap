from os import path

from setuptools import find_packages, setup

this_directory = path.abspath(path.dirname(__file__))
with open(path.join(this_directory, "README.rst")) as f:
    long_description = f.read()

setup(
    name="binmap",
    version="1.2.1",
    author="Jimmy Hedman",
    author_email="jimmy.hedman@gmail.com",
    description=(
        "Declare binary record layouts as dataclasses; type hints choose the struct "
        "format"
    ),
    long_description=long_description,
    long_description_content_type="text/x-rst",
    url="https://github.com/HeMan/binmap",
    project_urls={
        "Documentation": "https://binmap.readthedocs.io/",
        "Changelog": "https://binmap.readthedocs.io/en/latest/changelog.html",
        "Source": "https://github.com/HeMan/binmap",
        "Issues": "https://github.com/HeMan/binmap/issues",
        "Agent Skill": (
            "https://github.com/HeMan/binmap/blob/master/skills/binmap/SKILL.md"
        ),
    },
    license_expression="MIT",
    keywords=["binary", "struct", "dataclass", "parsing", "packing", "serialization"],
    packages=find_packages(include=["binmap", "binmap.*"]),
    package_data={"binmap": ["py.typed"]},
    python_requires=">=3.11",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Programming Language :: Python :: 3.15",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Typing :: Typed",
    ],
)
