import struct, sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    assert z.testzip() is None, 'CRC mismatch'
    names=z.namelist()
    assert len(names)==3, names
    expected={'square':(1080,1080),'story':(1080,1920),'landscape':(1200,628)}
    for name in names:
        dim=next((v for k,v in expected.items() if f'-{k}-' in name),None)
        assert dim,name
        data=z.read(name)
        assert data[:8]==b'\x89PNG\r\n\x1a\n'
        assert struct.unpack('>II',data[16:24])==dim
print('PASS archive CRCs, entry names, actual PNG pixel dimensions')
