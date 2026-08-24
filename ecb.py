import sys
import binascii
from Cryptodome.Cipher import AES

BLOCK_SIZE = 16

key = binascii.unhexlify('00112233445566778899aabbccddeeff')

def pad(s):
    pad_len = BLOCK_SIZE - len(s) % BLOCK_SIZE
    if pad_len == 0:
        pad_len = BLOCK_SIZE
    return (s + pad_len * chr(pad_len).encode('ascii'))

def unpad(s):
    return s[:-ord(s[len(s) - 1:])]

def encrypt(key, raw):
    raw = pad(raw)
    cipher = AES.new(key, AES.MODE_ECB)
    return cipher.encrypt(raw)

def decrypt(key, enc):
    cipher = AES.new(key, AES.MODE_ECB)
    dec = cipher.decrypt(enc)
    return unpad(dec)

def getopts(argv):
    opts = {}
    while argv:
        if argv[0][0] == '-':
            opts[argv[0]] = argv[1]
        argv = argv[1:]
    return opts

if __name__ == '__main__':
    myargs = getopts(sys.argv)

    if '-e' in myargs:
        plaintext = binascii.unhexlify(myargs['-e'])
        ciphertext = encrypt(key, plaintext)
        print('ciphertext: ' + binascii.hexlify(ciphertext).decode())
    elif '-d' in myargs:
        plaintext = binascii.unhexlify(myargs['-d'])
        ciphertext = decrypt(key, plaintext)
        print('ciphertext: ' + binascii.hexlify(ciphertext).decode())
    elif '-s' in myargs:
        plaintext = binascii.a2b_qp(myargs['-s'])
        ciphertext = encrypt(key, plaintext)
        print('ciphertext: ' + binascii.hexlify(ciphertext).decode())
    elif '-u' in myargs:
        ciphertext = binascii.unhexlify(myargs['-u'])
        plaintext = decrypt(key, ciphertext)
        print('plaintext: ' + binascii.b2a_qp(plaintext).decode())
    else:
        print("python3 ecb.py -e 010203040506")
        print("python3 ecb.py -s 'this is cool'")
        print("python3 ecb.py -d d25a16fe349cded7f6a2f2446f6da1c2")
        print("python3 ecb.py -u 9b43953eeb6c3b7b7971a8bec1a90819")
