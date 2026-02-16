import hashlib

def privacy_amplification(key_bits):
    bit_string = "".join(map(str, key_bits))
    hashed = hashlib.sha256(bit_string.encode()).hexdigest()
    return hashed
