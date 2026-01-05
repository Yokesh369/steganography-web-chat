# stego_eol.py         
from Crypto.PublicKey import RSA 
from Crypto.Cipher import PKCS1_OAEP 
import binascii 
 
# ---------- RSA KEY UTILITIES ---------- 
 
def generate_rsa_keypair(bits=2048): 
    key = RSA.generate(bits) 
    private_key_pem = key.export_key() 
    public_key_pem = key.publickey().export_key() 
    return private_key_pem, public_key_pem  # bytes 
 
def encrypt_with_public_key(message: str, public_key_pem: bytes) -> str: 
    key = RSA.import_key(public_key_pem) 
    cipher = PKCS1_OAEP.new(key) 
    ciphertext = cipher.encrypt(message.encode("utf-8")) 
    return binascii.hexlify(ciphertext).decode("utf-8")  # hex string 
 
def decrypt_with_private_key(cipher_hex: str, private_key_pem: bytes) -> str: 
    key = RSA.import_key(private_key_pem) 
    cipher = PKCS1_OAEP.new(key)   
    ciphertext = binascii.unhexlify(cipher_hex.encode("utf-8")) 
    plaintext = cipher.decrypt(ciphertext) 
    return plaintext.decode("utf-8") 
 
# ---------- BINARY HELPERS ---------- 
 
def text_to_binary(text: str) -> str: 
    return ''.join(f"{ord(c):08b}" for c in text) 
 
def binary_to_text(binary_str: str) -> str: 
    chunks = [binary_str[i:i+8] for i in range(0, len(binary_str), 8)] 
    chars = [chr(int(chunk, 2)) for chunk in chunks if len(chunk) == 8] 
    return ''.join(chars) 
 
# ---------- EOL ENCODER ---------- 
 
def eol_encode(css_content: str, binary_message: str) -> str: 
    """ 
    Hide binary_message bits using: 
      '0' -> '; ' (semicolon + space) 
      '1' -> ';\t' (semicolon + tab) 
    after each semicolon in css_content. 
    """ 
    result = [] 
    bit_index = 0 
    for ch in css_content: 
        if ch == ";" and bit_index < len(binary_message): 
            bit = binary_message[bit_index] 
            if bit == "0":
                  result.append("; ") 
            else: 
                result.append(";\t") 
            bit_index += 1 
        else: 
            result.append(ch) 
    # Note: if bits remain and no semicolons left, they are dropped 
    return ''.join(result) 
 
# ---------- EOL DECODER ---------- 
 
def eol_decode(css_content: str) -> str: 
    """ 
    Scan CSS and rebuild the binary string from: 
      space after ';' -> '0' 
      tab   after ';' -> '1' 
    """ 
    bits = [] 
    i = 0 
    length = len(css_content) 
    while i < length: 
        ch = css_content[i] 
        if ch == ";": 
            # look at next character, if any 
            if i + 1 < length: 
                nxt = css_content[i + 1] 
                if nxt == " ": 
                    bits.append("0") 
                elif nxt == "\t": 
                    bits.append("1") 
        i += 1 
    return ''.join(bits) 
 
# ---------- HIGH-LEVEL WRAPPERS ---------- 
 
def hide_message_in_css(plaintext: str, cover_css: str, public_key_pem: bytes) -> str: 
    """ 
    1) RSA encrypt plaintext -> hex 
    2) hex -> binary 
    3) EOL-encode into CSS 
    """ 
    cipher_hex = encrypt_with_public_key(plaintext, public_key_pem) 
    binary_payload = text_to_binary(cipher_hex) 
    stego_css = eol_encode(cover_css, binary_payload) 
    return stego_css 
 
def extract_message_from_css(stego_css: str, private_key_pem: bytes) -> str: 
    """ 
    1) Extract bits via EOL decode 
    2) binary -> hex string 
    3) RSA decrypt -> plaintext 
    """ 
    binary_payload = eol_decode(stego_css) 
    cipher_hex = binary_to_text(binary_payload) 
    plaintext = decrypt_with_private_key(cipher_hex, private_key_pem) 
    return plaintext