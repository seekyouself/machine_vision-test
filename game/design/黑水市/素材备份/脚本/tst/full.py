import sys,runpy; G='/home/user/machine_vision-test/game/tools/'
sys.argv=['x','assets','tst/mt/f','--cam',*sys.argv[1:],'--size','1600x900','--samples','16','--threads','2']; runpy.run_path(G+'render_rooms.py',run_name='__main__')
