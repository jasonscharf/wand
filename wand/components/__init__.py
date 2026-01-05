from wand.components.FileReadComponent import FileReadComponent
from wand.components.FileWriteComponent import FileWriteComponent
from wand.components.AESEncryptComponent import AESEncryptComponent
from wand.components.AESDecryptComponent import AESDecryptComponent
from wand.components.RSAEncryptComponent import RSAEncryptComponent
from wand.components.RSADecryptComponent import RSADecryptComponent
from wand.components.HuffmanEncodeComponent import HuffmanEncodeComponent
from wand.components.HTTPGetComponent import HTTPGetComponent
from wand.components.TCPServerComponent import TCPServerComponent
from wand.components.Base64EncodeComponent import Base64EncodeComponent
from wand.components.Base64DecodeComponent import Base64DecodeComponent
from wand.components.ToHexComponent import ToHexComponent
from wand.components.FromHexComponent import FromHexComponent
from wand.components.XORComponent import XORComponent
from wand.components.MD5Component import MD5Component
from wand.components.SHA1Component import SHA1Component
from wand.components.SHA256Component import SHA256Component
from wand.components.HexdumpComponent import HexdumpComponent
from wand.components.URLEncodeComponent import URLEncodeComponent
from wand.components.URLDecodeComponent import URLDecodeComponent
from wand.components.Base32EncodeComponent import Base32EncodeComponent
from wand.components.Base32DecodeComponent import Base32DecodeComponent
from wand.components.Base58EncodeComponent import Base58EncodeComponent
from wand.components.Base58DecodeComponent import Base58DecodeComponent
from wand.components.Base85EncodeComponent import Base85EncodeComponent
from wand.components.Base85DecodeComponent import Base85DecodeComponent
from wand.components.ToBinaryComponent import ToBinaryComponent
from wand.components.FromBinaryComponent import FromBinaryComponent
from wand.components.ToDecimalComponent import ToDecimalComponent
from wand.components.FromDecimalComponent import FromDecimalComponent
from wand.components.ToOctalComponent import ToOctalComponent
from wand.components.FromOctalComponent import FromOctalComponent
from wand.components.ToCharcodeComponent import ToCharcodeComponent
from wand.components.FromCharcodeComponent import FromCharcodeComponent
from wand.components.SHA3Component import SHA3Component
from wand.components.KeccakComponent import KeccakComponent
from wand.components.SHAKEComponent import SHAKEComponent
from wand.components.HMACComponent import HMACComponent
from wand.components.DESEncryptComponent import DESEncryptComponent
from wand.components.DESDecryptComponent import DESDecryptComponent
from wand.components.BlowfishEncryptComponent import BlowfishEncryptComponent
from wand.components.BlowfishDecryptComponent import BlowfishDecryptComponent
from wand.components.BLAKE2bComponent import BLAKE2bComponent
from wand.components.BLAKE2sComponent import BLAKE2sComponent
from wand.components.DNSLookupComponent import DNSLookupComponent
from wand.components.CertInfoComponent import CertInfoComponent
from wand.components.XMLBeautifyComponent import XMLBeautifyComponent
from wand.components.XMLMinifyComponent import XMLMinifyComponent
from wand.components.SQLBeautifyComponent import SQLBeautifyComponent
from wand.components.SQLMinifyComponent import SQLMinifyComponent
from wand.components.A1Z26CipherEncodeComponent import A1Z26CipherEncodeComponent
from wand.components.A1Z26CipherDecodeComponent import A1Z26CipherDecodeComponent
from wand.components.ROT13Component import ROT13Component
from wand.components.ReverseComponent import ReverseComponent
from wand.components.Argon2Component import Argon2Component
from wand.components.ScryptComponent import ScryptComponent
from wand.components.JSONBeautifyComponent import JSONBeautifyComponent
from wand.components.JSONMinifyComponent import JSONMinifyComponent
from wand.components.ADDComponent import ADDComponent
from wand.components.SUBComponent import SUBComponent
from wand.components.MultiplyComponent import MultiplyComponent
from wand.components.DivideComponent import DivideComponent
from wand.components.ANDComponent import ANDComponent
from wand.components.ORComponent import ORComponent
from wand.components.NOTComponent import NOTComponent
from wand.components.BitShiftLeftComponent import BitShiftLeftComponent
from wand.components.BitShiftRightComponent import BitShiftRightComponent
from wand.components.RotateLeftComponent import RotateLeftComponent
from wand.components.RotateRightComponent import RotateRightComponent
from wand.components.XORBruteForceComponent import XORBruteForceComponent
from wand.components.HammingDistanceComponent import HammingDistanceComponent
from wand.components.FromUNIXTimestampComponent import FromUNIXTimestampComponent
from wand.components.ToUNIXTimestampComponent import ToUNIXTimestampComponent
from wand.components.UNIXTimestampToWindowsFiletimeComponent import UNIXTimestampToWindowsFiletimeComponent
from wand.components.WindowsFiletimeToUNIXTimestampComponent import WindowsFiletimeToUNIXTimestampComponent
from wand.components.ParseDateTimeComponent import ParseDateTimeComponent
from wand.components.TranslateDateTimeFormatComponent import TranslateDateTimeFormatComponent
from wand.components.DateTimeDeltaComponent import DateTimeDeltaComponent
from wand.components.GetTimeComponent import GetTimeComponent
from wand.components.ExtractDatesComponent import ExtractDatesComponent

COMPONENT_REGISTRY = {
    "file_read": FileReadComponent,
    "file_write": FileWriteComponent,
    "aes_encrypt": AESEncryptComponent,
    "aes_decrypt": AESDecryptComponent,
    "rsa_encrypt": RSAEncryptComponent,
    "rsa_decrypt": RSADecryptComponent,
    "huffman_encode": HuffmanEncodeComponent,
    "http_get": HTTPGetComponent,
    "tcp_server": TCPServerComponent,
    "base64_encode": Base64EncodeComponent,
    "base64_decode": Base64DecodeComponent,
    "to_hex": ToHexComponent,
    "from_hex": FromHexComponent,
    "xor": XORComponent,
    "md5": MD5Component,
    "sha1": SHA1Component,
    "sha256": SHA256Component,
    "hexdump": HexdumpComponent,
    "url_encode": URLEncodeComponent,
    "url_decode": URLDecodeComponent,
    "base32_encode": Base32EncodeComponent,
    "base32_decode": Base32DecodeComponent,
    "base58_encode": Base58EncodeComponent,
    "base58_decode": Base58DecodeComponent,
    "base85_encode": Base85EncodeComponent,
    "base85_decode": Base85DecodeComponent,
    "to_binary": ToBinaryComponent,
    "from_binary": FromBinaryComponent,
    "to_decimal": ToDecimalComponent,
    "from_decimal": FromDecimalComponent,
    "to_octal": ToOctalComponent,
    "from_octal": FromOctalComponent,
    "to_charcode": ToCharcodeComponent,
    "from_charcode": FromCharcodeComponent,
    "sha3": SHA3Component,
    "keccak": KeccakComponent,
    "shake": SHAKEComponent,
    "hmac": HMACComponent,
    "des_encrypt": DESEncryptComponent,
    "des_decrypt": DESDecryptComponent,
    "blowfish_encrypt": BlowfishEncryptComponent,
    "blowfish_decrypt": BlowfishDecryptComponent,
    "blake2b": BLAKE2bComponent,
    "blake2s": BLAKE2sComponent,
    "dns_lookup": DNSLookupComponent,
    "cert_info": CertInfoComponent,
    "json_beautify": JSONBeautifyComponent,
    "json_minify": JSONMinifyComponent,
    "xml_beautify": XMLBeautifyComponent,
    "xml_minify": XMLMinifyComponent,
    "sql_beautify": SQLBeautifyComponent,
    "sql_minify": SQLMinifyComponent,
    "a1z26_encode": A1Z26CipherEncodeComponent,
    "a1z26_decode": A1Z26CipherDecodeComponent,
    "rot13": ROT13Component,
    "reverse": ReverseComponent,
    "argon2": Argon2Component,
    "scrypt": ScryptComponent,
    "add": ADDComponent,
    "sub": SUBComponent,
    "multiply": MultiplyComponent,
    "divide": DivideComponent,
    "and": ANDComponent,
    "or": ORComponent,
    "not": NOTComponent,
    "bit_shift_left": BitShiftLeftComponent,
    "bit_shift_right": BitShiftRightComponent,
    "rotate_left": RotateLeftComponent,
    "rotate_right": RotateRightComponent,
    "xor_brute_force": XORBruteForceComponent,
    "hamming_distance": HammingDistanceComponent,
    "from_unix_timestamp": FromUNIXTimestampComponent,
    "to_unix_timestamp": ToUNIXTimestampComponent,
    "unix_timestamp_to_windows_filetime": UNIXTimestampToWindowsFiletimeComponent,
    "windows_filetime_to_unix_timestamp": WindowsFiletimeToUNIXTimestampComponent,
    "parse_date_time": ParseDateTimeComponent,
    "translate_date_time_format": TranslateDateTimeFormatComponent,
    "date_time_delta": DateTimeDeltaComponent,
    "get_time": GetTimeComponent,
    "extract_dates": ExtractDatesComponent,
}
