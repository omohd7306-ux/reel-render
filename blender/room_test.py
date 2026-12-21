import runpy, os
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'room.py'), init_globals={'TEST_MAP': [0, 100, 150, 185]}, run_name='__main__')
