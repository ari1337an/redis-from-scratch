def none_resp():
    return b"$-1\r\n"

def null_array_resp():
    return b'*-1\r\n'

def ok_resp():
    return b'+OK\r\n'

def int_resp(val: int):
    return b":"+str(val).encode()+b"\r\n"

def addressing(address):
    return "["+str(address[0])+":"+str(address[1])+"] "