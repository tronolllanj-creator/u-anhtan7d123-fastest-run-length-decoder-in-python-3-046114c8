import os
from json import loads
from operator import mul
T1, T2 = bytearray(range(256)), bytearray(range(256))
T1[97:123] = b',' * 26
T2[48:58] = b' ' * 10
T2[10] = 32
fn = os.listdir('/input')[0]
fd = os.open('/input/' + fn, os.O_RDONLY)
data = os.read(fd, 2000000)
os.close(fd)
b = bytearray(data.translate(T1))
b[:] = b.translate(T1)
b[0] = 93 if len(b) > 0 and b[0] == 43 else 91
b[-1] = 93
c = loads(b)
lt = data.translate(T2).split()
out_fn = fn[:-2] + 'out'
out_fd = os.open('/output/' + out_fn, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
os.write(out_fd, b''.join(map(mul, lt, c)) + b'\n')
os.close(out_fd)