from setuptools import setup, find_packages

setup(
    name='eda_stlit',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'pandas>=2.2.2',
        'streamlit>=1.37.1',
        'seaborn>=0.13.2',
        'matplotlib>=3.9.2',
        'pyarrow>=15'
    ],
    entry_points={
        'console_scripts': [
            'eda_stlit=app:main',
        ],
    },
    description='A Streamlit application for Exploratory Data Analysis',
    author='Yunus Emre KAYAOGLU',
    url='https://github.com/yunusemrekayaoglu/EDA-with-Streamlit',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
)
