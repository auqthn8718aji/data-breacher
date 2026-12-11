1.

PS C:\Users\Student\ts\breach-checker> kubectl get pods 
NAME                        READY   STATUS    RESTARTS      AGE
backend-fd448cb59-j8hzv     0/1     Error     2 (39s ago)   40s
backend-fd448cb59-l2s58     0/1     Error     3 (26s ago)   39s


Errory:

  File "/usr/local/lib/python3.12/site-packages/gunicorn/workers/base.py", line 66, in __init__
    self.tmp = WorkerTmp(cfg)
               ^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/gunicorn/workers/workertmp.py", line 23, in __init__
    fd, name = tempfile.mkstemp(prefix="wgunicorn-", dir=fdir)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/tempfile.py", line 127, in _sanitize_params
    dir = gettempdir()
          ^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/tempfile.py", line 362, in _gettempdir
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No usable temporary directory found in ['/tmp', '/var/tmp', '/usr/tmp', '/app']


PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/backend -- id
uid=999(appuser) gid=999(appuser) groups=999(appuser)
PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/backend -- touch /etc/test
touch: cannot touch '/etc/test': Read-only file system
command terminated with exit code 1
PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/backend -- touch /tmp/test
PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/backend -- grep CapEff /proc/1/status
CapEff: 0000000000000000
PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/log -- touch /app/test
touch: cannot touch '/app/test': Read-only file system
command terminated with exit code 1
PS C:\Users\Student\ts\breach-checker> 

Q: który klucz z docker-compose.yml odpowiada któremu polu w manifeście?

Q: dlaczego strona działała, choć nowy Pod się nie uruchamiał (co Deployment robi ze starymi Podami przy zmianie wzoru Poda)?

Q: co oznacza CapEff: 0000000000000000?


2.
