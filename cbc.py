import sys
import binascii
from Cryptodome.Cipher import AES

BLOCK_SIZE = 16

key = binascii.unhexlify('00112233445566778899aabbccddeeff')

IV = binascii.unhexlify('0f1e2d3c4b5a69788796a5b4c3d2e1f0')

def pad(s):
    pad_len = BLOCK_SIZE - len(s) % BLOCK_SIZE
    if pad_len == 0:
        pad_len = BLOCK_SIZE
    return (s + pad_len * chr(pad_len).encode('ascii'))

def unpad(s):
    return s[:-ord(s[len(s) - 1:])]

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

def ecb_encrypt_block(key, block):
    cipher = AES.new(key, AES.MODE_ECB)
    return cipher.encrypt(block)

def ecb_decrypt_block(key, block):
    cipher = AES.new(key, AES.MODE_ECB)
    return cipher.decrypt(block)

def encrypt(key, raw):
    raw = pad(raw)
    ciphertext = b''
    prev = IV
    for i in range(0, len(raw), BLOCK_SIZE):
        block = raw[i:i + BLOCK_SIZE]
        block = xor_bytes(block, prev)
        enc_block = ecb_encrypt_block(key, block)
        ciphertext += enc_block
        prev = enc_block
    return ciphertext

def decrypt(key, enc):
    plaintext = b''
    prev = IV
    for i in range(0, len(enc), BLOCK_SIZE):
        block = enc[i:i + BLOCK_SIZE]
        dec_block = ecb_decrypt_block(key, block)
        plaintext += xor_bytes(dec_block, prev)
        prev = block
    return unpad(plaintext)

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
        print("python3 cbc.py -e 010203040506")
        print("python3 cbc.py -s 'Congratulations! You have earned the credit!'")
        print("python3 cbc.py -d <hex>")
        print("python3 cbc.py -u <hex>")
