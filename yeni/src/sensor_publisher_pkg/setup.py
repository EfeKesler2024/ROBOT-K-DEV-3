from setuptools import setup

package_name = 'sensor_publisher_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='user@example.com',
    description='Sensor Publisher Package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'sensor_publisher = sensor_publisher_pkg.sensor_publisher.sensor_publisher:main',
        ],
    },
)
