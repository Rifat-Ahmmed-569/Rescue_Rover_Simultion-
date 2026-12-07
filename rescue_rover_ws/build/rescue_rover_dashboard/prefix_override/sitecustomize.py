import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/rifat/rescue_rover_project/rescue_rover_ws/install/rescue_rover_dashboard'
