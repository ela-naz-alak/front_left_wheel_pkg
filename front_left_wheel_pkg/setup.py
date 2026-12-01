from setuptools import find_packages, setup

package_name = 'front_left_wheel_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ela',
    maintainer_email='ela@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "wheel_front_left = front_left_wheel_pkg.wheel_front_left:main",
            "wheel_front_left_info = front_left_wheel_pkg.wheel_front_left_info:main"
        ],
    },
)
