import socket

msg = """MSH|^~\\&|HIS|HOSP|MIRTH|HOSP|20261215124500||ADT^A01|MSG002|P|2.3.1
EVN||20261215124500
PID|1||MRN67890^^^HOSP^MR||KAMASANI^DHANA||19900101|M|||Bengaluru^KA^560001^IN
PV1|1|I|WARD^102^BED2||||DOCTOR^SMITH"""

data = b'\x0b' + msg.replace('\n', '\r').encode() + b'\x1c\x0d'
s = socket.create_connection(('localhost', 6661))
s.sendall(data)
print(s.recv(4096))
s.close()
print('SENT OK')