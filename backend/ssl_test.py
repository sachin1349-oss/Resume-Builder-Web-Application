import socket, ssl, traceback
host='ac-awcyqhe-shard-00-00.zasfnop.mongodb.net'
port=27017
print('Connecting to', host)
try:
    s=socket.create_connection((host,port),timeout=5)
    ctx=ssl.create_default_context()
    ss=ctx.wrap_socket(s, server_hostname=host)
    print('Success: protocol=', ss.version(), 'cipher=', ss.cipher())
    ss.close()
except Exception:
    traceback.print_exc()
    print('\nTrying insecure SSL (CERT_NONE)')
    try:
        s2=socket.create_connection((host,port),timeout=5)
        ctx2=ssl.create_default_context()
        ctx2.check_hostname=False
        ctx2.verify_mode=ssl.CERT_NONE
        ss2=ctx2.wrap_socket(s2, server_hostname=host)
        print('Insecure success: protocol=', ss2.version(), 'cipher=', ss2.cipher())
        ss2.close()
    except Exception:
        traceback.print_exc()
