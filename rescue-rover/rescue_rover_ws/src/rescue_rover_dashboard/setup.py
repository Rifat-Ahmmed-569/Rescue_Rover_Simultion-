from setuptools import find_packages, setup

package_name = 'rescue_rover_dashboard'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=('test',)),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/dashboard.launch.py']),
        ('share/' + package_name + '/templates', ['templates/index.html']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Rescue Rover Project Maintainer',
    maintainer_email='maintainer@todo.todo',
    description='Localhost camera dashboard for the Rescue Rover simulation.',
    license='TODO: choose and add a project license',
    tests_require=['pytest'],
    entry_points={'console_scripts': [
        'dashboard_node = rescue_rover_dashboard.dashboard_node:main',
    ]},
)
