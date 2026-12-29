from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("ganitchakshu")
except PackageNotFoundError:
    __version__ = "0.0.1"
