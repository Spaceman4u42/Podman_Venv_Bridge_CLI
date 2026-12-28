def main():
 import subprocess,sys; sys.argv.pop(0)
 subprocess.run(("podman","exec","--user","watcher","lucy-env","/var/home/watcher/lucy/venv/bin/python",*sys.argv))
if __name__=="__main__": main()
