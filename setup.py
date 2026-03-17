from setuptools import setup, Extension
from Cython.Build import cythonize

setup(
    ext_modules=cythonize(
        Extension("mi", ["mi.py"]),
        compiler_directives={
            'language_level': "3",      # Maksa pake syntax Python 3
            'always_allow_keywords': True # Biar lebih kompatibel
        }
    )
)
